from email_reader import fetch_unread_emails
from llm import generate_reply
from email_sender import send_email
from plyer import notification


def process_emails():
    emails = fetch_unread_emails()

    if not emails:
        notification.notify(
            title="Email Assistant",
            message="No new emails to process.",
            timeout=10
        )
        return

    for email in emails:
        reply = generate_reply(email["body"])
        # Extract sender email
        sender_email = email["from"][0][1]

        send_email(
            to_email=sender_email,
            subject=f"Re: {email['subject']}",
            body=reply
        )


if __name__ == "__main__":
    process_emails()