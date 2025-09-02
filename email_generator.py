# email_generator.py
from groq_client import client



def generate_email(name, purpose, tone, additional_info):
    prompt = f"""
    You are an AI email assistant. Write a professional email for the following:

    Recipient Name: {name}
    Purpose: {purpose}
    Tone: {tone}
    Additional Information: {additional_info}

    Generate a clear and concise email with proper structure.
    """
    try:
        response = client.chat.completions.create(


            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=250,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"⚠️ Error generating email: {str(e)}"






