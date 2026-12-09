# send email via smtp
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
# set a email for reciever or sender information 
# sender details
sender_email='brijeshpandey.tops@gmail.com'
# reciever details
reciever_email='bkpandey.pandey@gmail.com'
# set app password 
apppassword="enter your gmail app password"
# create a email services to send email 
message=MIMEMultipart()
message["From"]=sender_email
message["To"]=reciever_email
message["Subject"]="For sending an email of customers details"

# send email text
print("Enter your details here :")
print("===========================")
name=input("Enter Your name :")
email=input("Enter Your Email :")
mobile=input("Enter Your Mobile :")
msg=input("Enter Your Message :")

body=(

    "Hello\n"
    "Customer Name: " + name + "\n"
    "Customer Email: " + email + "\n"
    "Customer Mobile: " + mobile + "\n"
    "Customer Message: " + msg   
)
# attach email body
message.attach(MIMEText(body, "plain"))
# attach an image
file_path='brijesh.jpg'
# used an exception handling 

try:
    # connect email via gmail server 
    with open(file_path,'rb') as attachment:
        part=MIMEBase("application","octet-stream")
        part.set_payload(attachment.read())
        encoders.encode_base64(part)
        # attachment formate read in web
        part.add_header(
            "Content-Disposition",
            f"attachment; filename={file_path}"
        )
        message.attach(part)
        
    server=smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(sender_email,apppassword)
    # send email here
    server.sendmail(
        sender_email,
        reciever_email, 
        message.as_string()
    )
        
    #print success message after send email
    print("Thanks we are successfully send email just check your email for verify") 
    
    
except Exception as e:
    print("something went wrong while sending email please try again",e)









