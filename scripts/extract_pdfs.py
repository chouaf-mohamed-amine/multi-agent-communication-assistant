import os
from pypdf import PdfReader

pdf_folder = "raw_pdfs"
output_folder = "data"

# Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Loop through PDFs
for filename in os.listdir(pdf_folder):

    if filename.endswith(".pdf"):

        pdf_path = os.path.join(pdf_folder, filename)

        reader = PdfReader(pdf_path)

        text = ""

        # Extract text page by page
        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

        # Create txt filename
        txt_filename = filename.replace(".pdf", ".txt")

        txt_path = os.path.join(output_folder, txt_filename)

        # Save text
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"{filename} converted successfully!")

print("All PDFs converted!")