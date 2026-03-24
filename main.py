import smtplib as s
import pyttsx3 

engine = pyttsx3.init()

try:
    server = s.SMTP('smtp.gmail.com',587)
    server.ehlo()
    server.starttls()

# enter your email id and app password here


    server.login('Sender Email Id', 'App Password') # use app password for login

    subject = "test python"      # subject of email
    body = "I Love Python"       # body of email

    message = "Subject: {}\n\n{}".format(subject,body) 

    listadd = [
                "firstid@gmail.com",  # add the email id of receiver here
                "secondid@gmail.com",       # Can add multiple email id in list

            ]
    server.sendmail('Sender Email id',listadd,message) # use sender email id here

    print("send Email Successfull")
    engine.say("send Email Successfull")
    engine.runAndWait()

except Exception as e:
    print(f"Error: {e}")
finally:
    server.quit()


