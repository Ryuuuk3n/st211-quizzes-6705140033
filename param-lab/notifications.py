import smtplib

def send_email(to, subject):
    sever = smtplib.SMTP('smtp.example.com')
    sever.sendmail("noreply@example.com", to, subject)
    sever.quit()
    return True

def notify_user(user_email):
    send_email(user_email, "Welcome!")
    return f"Notification sent to {user_email}"