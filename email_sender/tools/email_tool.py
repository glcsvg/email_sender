import smtplib
from email.mime.text import MIMEText
from langchain.tools import tool

@tool
def send_email(to: str, subject: str, body: str) -> str:
    """Gönderilen adrese e-mail yollar."""
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = "bot@example.com"
    msg['To'] = to

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login("bot@example.com", "app_password")
        server.sendmail("bot@example.com", to, msg.as_string())

    return f"E-mail {to} adresine gönderildi."
