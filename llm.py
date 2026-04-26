from groq import Groq
import config

client = Groq(api_key=config.GROQ_API_KEY)

USER_STYLE = """
- Professional but friendly
- Short and clear
- Avoid fluff
- Natural tone
"""


def generate_reply(email_body):
    prompt = f"""
You are replying to an email as a real person.

Write a natural, human-like response.

Guidelines:
- Start with a friendly greeting (use the sender's name if available)
- Acknowledge the message briefly
- Answer clearly and helpfully
- Use a warm, conversational tone
- Do NOT repeat the original email
- Do NOT include subject or metadata.
- Reply to the email below.
- Do NOT add any signature or closing like "Best", "Regards", "Thanks"
- Do NOT write your name
- End the message naturally without sign-off

Style:
{USER_STYLE}

Email:
{email_body}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # ✅ updated model
        messages=[
            {"role": "system", "content": "You are a helpful email assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content.strip()