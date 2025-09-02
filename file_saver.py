# file_saver.py
import os
from fpdf import FPDF

def save_email_to_pdf(email):
    filename = "generated_email.pdf"
    file_path = os.path.join(os.getcwd(), filename)
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    for line in email.split("\n"):
        pdf.multi_cell(0, 10, line)

    pdf.output(file_path)
    return file_path

def save_email_to_txt(email):
    filename = "generated_email.txt"
    file_path = os.path.join(os.getcwd(), filename)
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(email)
    return file_path
