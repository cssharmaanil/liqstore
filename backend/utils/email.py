import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
FROM_EMAIL = os.getenv("FROM_EMAIL", "noreply@liquorstore.com")

def send_email(to_email: str, subject: str, body: str, html_body: str = None):
    """
    Send an email using SMTP.
    
    Args:
        to_email: Recipient email address
        subject: Email subject
        body: Plain text email body
        html_body: Optional HTML email body
    """
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = FROM_EMAIL
        msg["To"] = to_email

        # Add plain text part
        text_part = MIMEText(body, "plain")
        msg.attach(text_part)

        # Add HTML part if provided
        if html_body:
            html_part = MIMEText(html_body, "html")
            msg.attach(html_part)

        # Send email
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            if SMTP_USERNAME and SMTP_PASSWORD:
                server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.send_message(msg)
    except Exception as e:
        print(f"Failed to send email: {str(e)}")
        raise

def send_order_confirmation_email(to_email: str, order_number: str, order_total: float):
    """
    Send order confirmation email.
    
    Args:
        to_email: Customer email address
        order_number: Order number
        order_total: Total order amount
    """
    subject = f"Order Confirmation - {order_number}"
    body = f"""
    Thank you for your order!
    
    Order Number: {order_number}
    Total: ${order_total:.2f}
    
    Your order is being processed and will be ready for pickup soon.
    
    Thank you for shopping with us!
    """
    html_body = f"""
    <html>
      <body>
        <h2>Thank you for your order!</h2>
        <p><strong>Order Number:</strong> {order_number}</p>
        <p><strong>Total:</strong> ${order_total:.2f}</p>
        <p>Your order is being processed and will be ready for pickup soon.</p>
        <p>Thank you for shopping with us!</p>
      </body>
    </html>
    """
    send_email(to_email, subject, body, html_body)

