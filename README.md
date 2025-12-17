# AI Book Summarizer

## Overview
This project is an intelligent book summarization tool that leverages Google's Gemini AI to extract deep insights from PDF manuscripts. Unlike generic summarizers, it uses advanced prompt engineering to role-play as the original author, producing high-quality, topic-specific summaries with authoritative tone and precision.

It is currently configured to analyze "The Almanack of Naval Ravikant" (input as `naval.pdf`) and generate concise, expert-level insights on specific topics (default: "Money").

## Features
-   **Targeted Summarization**: Extracts text from PDFs and filters for specific topics (e.g., Money, Happiness, Wealth).
-   **Robust AI Integration**: Uses the `google-genai` SDK to interact with Gemini models.
-   **Smart Fallback System**: Automatically handles API overloads (503 errors) by falling back to alternative models (`gemini-2.5-flash` -> `gemini-1.5-flash` -> `gemini-1.5-flash-001`) and implementing exponential backoff.
-   **Advanced Prompt Engineering**: Custom system prompts ensure the AI adopts the persona of the author and adheres to strict formatting and content rules.
-   **PDF Processing**: Efficiently reads and extracts text from selected page ranges using `PyPDF2`.

## Tech Stack
-   **Language**: Python 3.13+
-   **AI Engine**: Google Gemini (Flash 2.5 & 1.5 models)
-   **Dependencies**:
    -   `google-genai`: Official Google GenAI SDK.
    -   `PyPDF2`: For PDF text extraction.
    -   `python-dotenv`: For secure environment variable management.

## Prerequisites
-   Python 3.10 or higher.
-   A Google Cloud Project with the Gemini API enabled.
-   An API Key from Google AI Studio.

## Installation

1.  **Clone the repository** (if applicable) or navigate to the project folder.

2.  **Install the required packages**:
    ```bash
    pip install google-genai PyPDF2 python-dotenv
    ```

3.  **Set up environment variables**:
    Create a `.env` file in the root directory and add your Google API Key:
    ```env
    GOOGLE_API_KEY=your_actual_api_key_here
    ```

4.  **Add your PDF**:
    Place the PDF file you want to summarize in the root directory and rename it to `naval.pdf` (or update functionality in `main.py`).

## Usage

Run the main script:
```bash
python main.py
```

The script will:
1.  Load the API key.
2.  Extract text from the specified pages of the PDF.
3.  Send the text and a strict system prompt to the Gemini API.
4.  Print a numbered, expert-level summary of the chosen topic to the console.

## Project Structure
-   `main.py`: The core entry point. Handles PDF loading, API client initialization, retry logic, and fallback strategies.
-   `prompts.py`: Contains the system instructions and prompt generation logic, defining the AI's persona and constraints.
-   `api_test.py`: A diagnostic script to verify your API Key and connection to Google Gemini servers.
-   `test_pdf.py`: A utility script to verify that `PyPDF2` can correctly read and extract text from your PDF file.
-   `.env`: Stores sensitive configuration (API Key).

## Configuration
You can adjust the following variables in `main.py`:
-   `topic`: The specific concept you want to summarize (e.g., "money", "happiness").
-   `max_tokens`: The length of the generated summary (default: 8192).
-   `start_page` / `end_page`: The specific range of pages to analyze in the PDF.
