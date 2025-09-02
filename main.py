# main.py
import gradio as gr
from email_generator import generate_email
from file_saver import save_email_to_pdf, save_email_to_txt
from tone_tracker import update_tone_count, visualize_tone_usage

def email_assistant(name, purpose, tone, additional_info):
    email_content = generate_email(name, purpose, tone, additional_info)
    pdf_path = save_email_to_pdf(email_content)
    txt_path = save_email_to_txt(email_content)

    update_tone_count(tone)
    graph_path = visualize_tone_usage()

    return email_content, pdf_path, txt_path, graph_path

interface = gr.Interface(
    fn=email_assistant,
    inputs=[
        gr.Textbox(label="Recipient Name"),
        gr.Textbox(label="Email Purpose"),
        gr.Dropdown(["formal", "casual", "apologetic", "persuasive"], label="Tone"),
        gr.Textbox(label="Additional Information"),
    ],
    outputs=[
        gr.Textbox(label="Generated Email"),
        gr.File(label="Download as PDF"),
        gr.File(label="Download as TXT"),
        gr.Image(label="Tone Distribution Graph"),
    ],
    title="Personalized AI Email Assistant",
    description="Generate customized professional emails with tone visualization."
)

interface.launch()
