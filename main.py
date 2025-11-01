import pyttsx3
from pypdf import PdfReader
from tkinter.filedialog import askopenfilename

book = askopenfilename(title="Choose a PDF file", filetypes=[("PDF Files", "*.pdf")])
if not book:
    print("No file selected.")
    exit()


pdf_reader = PdfReader(book)
num_pages = len(pdf_reader.pages)


engine = pyttsx3.init()
engine.setProperty('rate', 160) 
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id) 


for num, page in enumerate(pdf_reader.pages, start=1):
    text = page.extract_text()
    if text:
        print(f"Reading page {num}/{num_pages}...")
        engine.say(text)
        engine.runAndWait()
    else:
        print(f"Skipping page {num} (no readable text)")

engine.stop()
