#==========================================================
#Program:  Simple Gmail mail sender
#Author:   Riya Jain
#Purpose:  Send mail using Python SMTP
#==========================================================

import smtplib
from email.message import EmailMessage

#----------------------------------------------------------
#Function:    Marvellous_send_mail
#Description: Send email using Gmail SMTP server    
#----------------------------------------------------------

def send_mail(sender,app_password,receiver,subject,body):

    msg = EmailMessage()

    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject

    msg.set_content(body)

    smtp = smtplib.SMTP_SSL("smtp.gmail.com",465)
    smtp.login(sender,app_password)
    smtp.send_message(msg)

    smtp.quit()

#----------------------------------------------------------
#Function:      main    
#Description:   Driver code
#----------------------------------------------------------

def main():

    sender_email = "rj67785@gmail.com"

    app_password ="wdgy nobg olhz uvup"

    receiver_email ="riyaajainn8@gmail.com"

    subject = "Test Mail from python script"

    body = """Jay Ganesh,

    This is a test email sent using Marvellous Python.

    Regards,
    Marvellous Infosystems
    """

    send_mail(sender_email,app_password,receiver_email,subject,body)

    print("Marvellous Mail Sent Successfully")

#----------------------------------------------------------
#                  Program Entry Point
#----------------------------------------------------------

if __name__ == "__main__":
    main()