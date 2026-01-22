import csv
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
import smtplib
import os
to = []
with open(r'C:\Users\manuj\Desktop\Auto_Mailer\email.csv', newline="") as csvfile:
	spamreader = csv.reader(csvfile, delimiter=" ", quotechar="|")
	for email in spamreader:
		to.append(email)


# send our email message 'msg' to our boss
def message(subject="Pyhton Notification",
			text="", img=None, attachment=None):
	
	# build message contents
	msg = MIMEMultipart()
	
	# Add Subject
	msg['Subject'] = subject
	msg['X-Priority'] = '1'
	# Add text contents
	msg.attach(MIMEText(text))

	# Check if we have anything
	# given in the img parameter
	if img is not None:

		# Check whether we have the
		# lists of images or not!
		if type(img) is not list:
			
			# if it isn't a list, make it one
			img = [img]

		# Now iterate through our list
		for one_img in img:
			
			# read the image binary data
			img_data = open(one_img, 'rb').read()
			
			# Attach the image data to MIMEMultipart
			# using MIMEImage,
			# we add the given filename use os.basename
			msg.attach(MIMEImage(img_data,
								name=os.path.basename(one_img)))

	# We do the same for attachments
	# as we did for images
	if attachment is not None:

		# Check whether we have the
		# lists of attachments or not!
		if type(attachment) is not list:
			
			# if it isn't a list, make it one
			attachment = [attachment]

		for one_attachment in attachment:

			with open(one_attachment, 'rb') as f:
				
				# Read in the attachment using MIMEApplication
				file = MIMEApplication(
					f.read(),
					name=os.path.basename(one_attachment)
				)
			file['Content-Disposition'] = f'attachment;\
			filename="{os.path.basename(one_attachment)}"'
			
			# At last, Add the attachment to our message object
			msg.attach(file)
	return msg


def mail():
	
	# initialize connection to our email server,
	# we will use gmail here
	smtp = smtplib.SMTP('smtp.gmail.com', 587)
	smtp.ehlo()
	smtp.starttls()
	
	# Login with your email and password
	smtp.login('shreegt20@gmail.com', 'gicabuzkuttjlayp')
	
	
	# Call the message function
	msg = message("Offer// Pre-Mix & Post Mix Ramming Mass// SHREE GANESH TRADERS", 
"""
Dear Sir,

Good Day!!  
Please find below details and also find attached Company Profile.
It is our privilege to introduce ourselves,SHREE GANESH TRADERS, INDIA, as a premier traders of Various Quartz Product in different forms of Powder, Lumps,  Micro fine particle sizes as per the Customer’s Specifications.
Apart of the above products we are very much strong in manufacturing of POST MIX & PRE-MIXED RAMMING MASS.  We are using QUARTZ & QUARTZITE LUMPS in process of the Ramming Mass.
At present we are supplying this product to 5 - 50MT FURNACES.
Also we have a regular Export at Kuwait & Africa.
Please find below technical specification of our product
				
RAMMING MASS (POST MIX):
Silica Sio₂ = 99.27%
Alumina Al₂O₃ = 0.04%
Ferro Oxide Fe₂O₃ = 0.04%
Titanium Dioxide TiO₂ = 0.08%
Magnesium Oxide MgO = 0.11%
Sodium Oxide Na₂O = 0.05%
Loss on Ignition: 0.08%
Sintering Temperature: 1200° C
Approximate Temperature: 1700° C
		
RAMMING MASS (PRE MIX):
Silica Sio₂ = 99.27%
Alumina Al₂O₃ = 0.04%
Ferro Oxide Fe₂O₃ = 0.04%
Titanium Dioxide TiO₂ = 0.08%
Magnesium Oxide MgO = 0.11%
Sodium Oxide Na₂O = 0.05%
Boric Acid H₃BO₃ = 1.20%
Loss on Ignition: 0.08%
Sintering Temperature: 1200° C
Approximate Temperature: 1700° C
We would like to request you to kindly award us with your valuable inquiry. 
Please feel free to contact us for further assistance.
				
With Best Regards,
Bhupendra Singh 
+91 7698931889""",
				r"C:\Users\manuj\Documents\att1.jpg",
				r"C:\Users\manuj\Downloads\Company_Profile.pdf")
	
	
	# Provide some data to the sendmail function!
	smtp.sendmail(from_addr="shreegt20@gmail.com",
				to_addrs=to, msg=msg.as_string())
	
	# Finally, don't forget to close the connection
	smtp.quit()


mail()
		
