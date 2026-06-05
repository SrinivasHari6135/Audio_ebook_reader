from pypdf import PdfReader
from gtts import gTTS
import os

def pdf_to_audio(pdf_path, output_audio_path="output.mp3", language="en"):
    # Step 1: Extract text from PDF
    reader = PdfReader(pdf_path)
    full_text = ""
    for page_num, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            full_text += text + " "
        else:
            print(f"Warning: No text found on page {page_num + 1}")
    if not full_text.strip():
        print("No text could be extracted from the PDF.")
        return
    print(f"Extracted {len(full_text)} characters from {len(reader.pages)} pages.")
    # Step 2: Convert text to speech
    tts = gTTS(text=full_text, lang=language, slow=False)
    # Step 3: Save audio file
    tts.save(output_audio_path)
    print(f"Audio saved to: {os.path.abspath(output_audio_path)}")

# --- Run it ---
pdf_to_audio(r"C:\\practice\\abook\\filedocument\\filehandlingebook.pdf", r"C:\\practice\\abook\\output.mp3", language="en")              