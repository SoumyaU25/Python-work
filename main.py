import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Sender and receiver
sender_email = "soumyau2507@gmail.com"
receiver_email = ["aryanmalhotra112003@gmail.com","panwaranchal1708@gmail.com"]

# App password (not your normal Gmail password)
password = "anxa iweb gwho khbd"

# Create the email
msg = MIMEMultipart()
msg["From"] = sender_email
msg["To"] = receiver_email
msg["Subject"] = "Test Email from Python"

body = "Hello! This email was sent automatically using Python SMTP."
msg.attach(MIMEText(body, "plain"))

# Connect to Gmail SMTP server
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()  # Encrypt connection

# Login
server.login(sender_email, password)

# Send email
server.sendmail(sender_email, receiver_email, msg.as_string())

print("Email sent successfully!")

# Close connection
server.quit()