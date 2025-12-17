# Sending an Email

import smtplib # Simple Mail Transfer Protocol Library
import ssl
from email.message import EmailMessage

sender = "yardenvlogs1@gmail.com"
receiver = "GiladS.Yarden@gmail.com"
password = "yjak injz jdbu lvph" # custom password created to be able to send an email via pyhton
subject = "Python Test Email"
body = "Hey Gilad,\n \nI coded a project to send you this email. I hope you think this is cool.\n \nThank you and all the best,\nErez Yarden"

# This is the header
message = f"""FROM: Erez's Python Testing App{sender}
TO: Gilad{receiver}
SUBJECT: {subject}\n
{body}
"""

server = smtplib.SMTP("smtp.gmail.com", 587) # 587 is the default mail submission port
server.starttls()

try:
    server.login(sender, password)
    print("Logged in ...")
    server.sendmail(sender, receiver, message)
    print("Email has been sent")

except smtplib.SMTPAuthenticationError:
    print("Unable to send email")