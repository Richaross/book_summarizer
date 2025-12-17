import PyPDF2
import os

print("Testing PDF...")
if not os.path.exists("naval.pdf"):
    print("naval.pdf not found")
else:
    try:
        with open("naval.pdf", "rb") as f:
            reader = PyPDF2.PdfReader(f)
            print(f"Pages: {len(reader.pages)}")
            if len(reader.pages) > 23:
                text = reader.pages[23].extract_text()
                print(f"Page 23 text sample: {text[:100]}")
            else:
                print("Not enough pages")
            
            # Read all text like main.py
            book = ""
            start_page = 23
            end_page = len(reader.pages)
            for page in reader.pages[start_page:end_page]:
                book += page.extract_text()
            print(f"Total extracted chars: {len(book)}")
            
    except Exception as e:
        print(f"Error: {e}")
