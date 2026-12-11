from ftplib import FTP

ftp = FTP()
ftp.connect("172.17.0.2", 21)
ftp.login("admin", "admin123")
print("Login successful!")
