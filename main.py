from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)

context = input("Enter email context: ")
tone =  input("Enter tone: ")
recipient = input("Enter recipient type: ")

prompt = f"""
Write a professional email.

Context: {context}
Tone: {tone}
Recipient: {recipient}

This email should:
- Have a subject line
- Be professional
- Be clear and concise
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": "You are a professional email writing assistant"
        },
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature = 0.7
)

email_output = response.choices[0].message.content

print("\nGenerated Email:\n")
print(email_output)