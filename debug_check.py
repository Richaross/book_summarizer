
print("Debug: Script started.")
import os
print(f"Debug: CWD is {os.getcwd()}")

if os.path.exists("potter.pdf"):
    print("Debug: potter.pdf exists.")
else:
    print("Debug: potter.pdf NOT found.")

print("Debug: Importing PyPDF2...")
import PyPDF2
print("Debug: PyPDF2 imported.")

print("Debug: Importing google.genai...")
from google import genai
print("Debug: google.genai imported.")
