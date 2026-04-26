from dotenv import load_dotenv
import os

load_dotenv()

EMAIL = os.getenv("EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

IMAP_SERVER = "imap.gmail.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Safety switch
TEST_MODE = False    # True = won't send real emails
 # False = will send real emails