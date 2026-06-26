import smtplib
from email.mime.text import MIMEText

SENDER_EMAIL = "pmintership01@gmail.com"
APP_PASSWORD = "watlthglibnlrlmt"
RECEIVER_EMAIL = "yukesh2023cyber@gmail.com"

def send_alert(message):

    print("🚨 ALERT:", message)

    try:
        msg = MIMEText(message)
        msg["Subject"] = "🚨 Machine Failure Alert"
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECEIVER_EMAIL

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.ehlo()
        server.starttls()
        server.ehlo()

        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        server.close()

        print("✅ Email sent successfully")

    except Exception as e:
        print("❌ Email failed:", e)