import os
import time
import PyPDF2
from dotenv import load_dotenv, find_dotenv
from google import genai
from google.genai import types
from google.genai import errors
import prompts

# --- Configuration ---
PDF_PATH = "potter.pdf"
TOPIC = "magic"
TEMPERATURE = 0.3
MAX_TOKENS = 8192
START_PAGE = 7
END_OFFSET = 23 # Pages from the end to skip
MODELS_TO_TRY = ["gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]

def setup_client():
    """Initializes the Gemini API client."""
    _ = load_dotenv(find_dotenv())
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables.")
    return genai.Client(api_key=api_key)

def extract_text_from_pdf(filepath, start_page, end_offset):
    """
    Efficiently extracts text from a PDF file.
    """
    print(f"Extracting text from {filepath}...")
    if not os.path.exists(filepath):
        # Fallback for testing if potter.pdf misses, though user set it.
        print(f"⚠️ File {filepath} not found.")
        return ""

    text_parts = []
    with open(filepath, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        total_pages = len(reader.pages)
        end_page = total_pages - end_offset
        
        # Validate ranges
        if start_page < 0: start_page = 0
        if end_page > total_pages: end_page = total_pages
        if start_page >= end_page:
            print("⚠️ Invalid page range for extraction.")
            return ""

        for page_number in range(start_page, end_page):
            try:
                page = reader.pages[page_number]
                text = page.extract_text()
                if text:
                    text_parts.append(text)
            except Exception as e:
                print(f"Error extracting page {page_number}: {e}")
                
    full_text = " ".join(text_parts)
    print(f"✓ Extracted {len(full_text)} characters.")
    return full_text

def get_summary(client, prompt, system_message, models, temperature, max_tokens):
    """
    Generates a summary with robust error handling and fallback models.
    """
    for model_name in models:
        print(f"\nTrying model: {model_name}...")
        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=system_message,
                        temperature=temperature,
                        max_output_tokens=max_tokens
                    )
                )
                
                if not response.text:
                    finish_reason = "Unknown"
                    if response.candidates and response.candidates[0].finish_reason:
                        finish_reason = response.candidates[0].finish_reason
                    print(f"⚠️ No text returned. Reason: {finish_reason}")
                    continue 
                
                return response.text

            except errors.ServerError:
                print(f"Model {model_name} overloaded (Attempt {attempt+1}/3). Waiting...")
                time.sleep(2 * (attempt + 1))
            
            except errors.ClientError as e:
                error_str = str(e)
                if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
                    print(f"⚠️ Quota exceeded for {model_name}. (Free tier limit reached).")
                    print("   Switching to next model...")
                    break # Break inner loop to try next model
                elif "404" in error_str:
                    print(f"❌ Model {model_name} not found.")
                    break
                else:
                    print(f"❌ Client Error with {model_name}: {e}")
                    break
            
            except Exception as e:
                print(f"Unexpected error with {model_name}: {e}")
                break
                
    raise Exception("All models failed to generate a summary.")

def main():
    print("Starting AI Book Summarizer...")
    
    # 1. Setup
    try:
        client = setup_client()
    except ValueError as e:
        print(e)
        return

    # 2. Extract Text
    try:
        book_text = extract_text_from_pdf(PDF_PATH, START_PAGE, END_OFFSET)
        if not book_text:
            print("No text extracted. Exiting.")
            return
    except Exception as e:
        print(f"Critical error reading PDF: {e}")
        return

    # 3. Prepare Prompts
    system_message = prompts.system_message
    prompt = prompts.generate_prompt(book_text, TOPIC)

    # 4. Generate Summary
    try:
        summary = get_summary(
            client=client,
            prompt=prompt,
            system_message=system_message,
            models=MODELS_TO_TRY,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS
        )
        print("\n" + "="*40)
        print("          SUMMARY RESULT          ")
        print("="*40 + "\n")
        print(summary)
        
    except Exception as e:
        print(f"\n❌ Failed to generate summary: {e}")

if __name__ == "__main__":
    main()
