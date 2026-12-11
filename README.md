# FTP Security Lab

A hands-on cybersecurity lab built on **Kali Linux**, **Docker**, **Python**, and **Wireshark** to understand FTP service enumeration, port scanning, authentication testing, brute-force concepts, and network traffic analysis.

> ⚠️ **Disclaimer:** This project is intended strictly for educational purposes and authorized lab environments. Do not use these techniques against systems without explicit permission.

---

## 📌 Overview

This project demonstrates a basic penetration-testing workflow against an intentionally configured FTP service running inside a Docker container.

The lab was built to understand what happens at different stages of an FTP security assessment:

1. Start an intentionally vulnerable FTP server using Docker.
2. Identify the FTP service and its exposed ports.
3. Test connectivity to the FTP service.
4. Perform TCP connection-based scanning.
5. Experiment with SYN scanning.
6. Attempt FTP authentication.
7. Perform a controlled password-list-based brute-force test.
8. Observe FTP authentication traffic using Wireshark.
9. Understand the difference between the Docker container's internal network and the host's published ports.

---

# 🏗️ Lab Architecture

```text
                         Kali Linux
                    ┌──────────────────┐
                    │                  │
                    │  Python Scripts  │
                    │                  │
                    │  • Port Check    │
                    │  • Connect Scan  │
                    │  • SYN Scan      │
                    │  • FTP Login     │
                    │  • Brute Force   │
                    │                  │
                    └────────┬─────────┘
                             │
                             │ FTP
                             │ localhost:2121
                             ▼
                    ┌──────────────────┐
                    │      Docker      │
                    │                  │
                    │     vulnftp      │
                    │                  │
                    │   fauria/vsftpd  │
                    │                  │
                    │   FTP : 21       │
                    │   Passive ports │
                    │   21100-21110   │
                    │                  │
                    └──────────────────┘

                       Wireshark
                           │
                           ▼
                  Network traffic analysis
```

---

# 🐳 Docker Lab Environment

The FTP server runs inside a Docker container using the:

```text
fauria/vsftpd
```

Docker container:

```text
Container name: vulnftp
```

The FTP service inside the container listens on:

```text
21/tcp
```

The container's FTP port is published to the Kali host as:

```text
localhost:2121
```

### Port Mapping

| Container Port | Host Port | Purpose |
|---|---:|---|
| 21/tcp | 2121 | FTP control connection |
| 21100/tcp | 21100 | FTP passive mode |
| 21101/tcp | 21101 | FTP passive mode |
| ... | ... | ... |
| 21110/tcp | 21110 | FTP passive mode |

The passive FTP port range is:

```text
21100-21110
```

---

# ⚙️ FTP Configuration

The Docker container was configured with an intentionally simple lab account:

```text
Username: admin
Password: <configured lab password>
```

The FTP server uses passive mode:

```text
PASV_ENABLE=YES
PASV_MIN_PORT=21100
PASV_MAX_PORT=21110
```

Other relevant configuration includes:

```text
FILE_OPEN_MODE=0666
LOCAL_UMASK=077
PASV_PROMISCUOUS=NO
PORT_PROMISCUOUS=NO
REVERSE_LOOKUP_ENABLE=YES
```

The actual lab password is intentionally **not included in this public repository**.

---

# 🔍 Project Workflow

The project follows a simplified penetration-testing workflow:

```text
Docker FTP Server
       │
       ▼
Port Connectivity Check
       │
       ▼
TCP Connect Scan
       │
       ▼
SYN Scan
       │
       ▼
FTP Authentication
       │
       ▼
Controlled Brute Force
       │
       ▼
Wireshark Traffic Analysis
```

Each stage was implemented to understand a different cybersecurity concept.

---

# 📁 Project Structure

```text
ftp-security-lab/
│
├── ftp_port_check.py
├── connect_scanner.py
├── syn_scanner.py
├── ftp_login.py
├── ftp_bruteforce.py
├── README.md
└── .gitignore
```

The password wordlist used for brute-force testing is intentionally excluded from GitHub.

---

# 🐍 Python Scripts

## 1. `ftp_port_check.py`

A basic socket connectivity test for the FTP service.

It checks whether the FTP port can be reached and demonstrates the use of:

```python
socket.connect_ex()
```

Concepts practiced:

- TCP sockets
- IP addresses
- Ports
- Connection testing
- Return values from socket operations

---

## 2. `connect_scanner.py`

A TCP connect scanner used to check whether selected ports are accepting TCP connections.

Concepts practiced:

- TCP connection establishment
- Port scanning
- Socket programming
- Timeouts
- Open/closed port detection

A TCP connect scan completes the TCP handshake before determining that a port is accessible.

---

## 3. `syn_scanner.py`

A SYN-based port scanner demonstrating the concept of a TCP SYN scan.

A SYN scan sends:

```text
SYN
```

and analyzes the response.

Typical responses:

```text
SYN/ACK  → Port likely open
RST      → Port likely closed
```

Concepts practiced:

- TCP three-way handshake
- SYN packets
- RST packets
- Raw sockets
- Network-level scanning

> Running raw-socket operations may require elevated privileges on Linux.

---

## 4. `ftp_login.py`

A Python script that attempts to authenticate to the FTP server.

The script demonstrates:

```text
FTP server connection
        ↓
Username
        ↓
Password
        ↓
Authentication response
```

Concepts practiced:

- FTP protocol
- Client-server communication
- Authentication
- Python FTP libraries
- Exception handling

---

## 5. `ftp_bruteforce.py`

A controlled password-list-based FTP authentication tester.

The script attempts multiple passwords against the intentionally configured lab account.

Concepts practiced:

- Authentication testing
- Wordlists
- Automated login attempts
- Loops
- Error handling
- Security implications of weak passwords

The password list is excluded from the public repository using `.gitignore`.

---

# 🦈 Wireshark Analysis

Wireshark was used to observe the network traffic generated during the FTP authentication process.

The purpose was not just to make the login work, but to understand **what is actually transmitted over the network**.

FTP normally uses separate connections for:

- Control communication
- Data transfer

The control connection is used for commands such as:

```text
USER
PASS
PWD
LIST
RETR
STOR
```

This makes FTP useful for understanding why unencrypted protocols can expose sensitive information when traffic can be observed.

---

# 🔐 Security Lessons

This project demonstrates several important cybersecurity concepts.

### 1. Open ports expose services

A service listening on a network port becomes a potential attack surface.

For example:

```text
21/tcp → FTP
```

does not automatically mean the service is vulnerable, but it tells an attacker that a service is available for further enumeration.

---

### 2. Authentication is an attack surface

If an FTP service accepts username/password authentication, weak credentials can become a security problem.

Automated password testing demonstrates why:

- Strong passwords matter.
- Rate limiting matters.
- Account lockout matters.
- Monitoring authentication attempts matters.

---

### 3. FTP is not designed for secure credential transmission

Traditional FTP does not provide encryption for normal authentication traffic.

This is why protocols such as:

```text
SFTP
FTPS
```

are preferred when confidentiality and credential protection are required.

---

### 4. Port scanning reveals network information

Different scanning techniques provide different levels of information.

For example:

```text
TCP Connect Scan
        ↓
Completes TCP connection
        ↓
Application/service can be contacted
```

Whereas:

```text
SYN Scan
        ↓
SYN
        ↓
Analyze SYN/ACK or RST
        ↓
Determine port state
```

Understanding these differences is important when studying network reconnaissance.

---

# 🐳 Docker Networking Concept

One important concept learned during this project was the difference between a **container port** and a **host-published port**.

Inside the Docker network, the FTP service listens on:

```text
172.17.x.x:21
```

The Kali host accesses the published service through:

```text
localhost:2121
```

Conceptually:

```text
Kali
localhost:2121
      │
      │ Docker port mapping
      ▼
Container
:21
```

Therefore, these are two different network paths:

```text
Container IP → container port 21
Host IP      → published port 2121
```

Docker performs the port forwarding between them.

---

# 🛠️ Technologies Used

- **Kali Linux**
- **Docker**
- **Python 3**
- **Socket Programming**
- **FTP**
- **vsftpd**
- **Wireshark**
- **Git**
- **GitHub**

---

# 📚 Concepts Practiced

This project helped reinforce:

- TCP/IP fundamentals
- TCP three-way handshake
- Port numbers
- Socket programming
- TCP Connect scanning
- SYN scanning
- Raw sockets
- FTP protocol
- FTP authentication
- Password-list attacks
- Network traffic analysis
- Docker containers
- Docker port mapping
- Linux networking
- Git/GitHub workflow

---

# 🚀 Running the Lab

## 1. Start the Docker container

Make sure the FTP container is running:

```bash
docker ps
```

The container should appear as:

```text
vulnftp
```

---

## 2. Verify the FTP port

From Kali:

```bash
nc -vz localhost 2121
```

or use the Python port-check script:

```bash
python3 ftp_port_check.py
```

---

## 3. Test FTP Login

Run:

```bash
python3 ftp_login.py
```

The script should attempt authentication against the configured lab FTP server.

---

## 4. Run the Connect Scanner

```bash
python3 connect_scanner.py
```

This demonstrates TCP connection-based port scanning.

---

## 5. Run the SYN Scanner

Because raw sockets generally require elevated privileges:

```bash
sudo python3 syn_scanner.py
```

---

## 6. Run the FTP Brute-Force Demonstration

```bash
python3 ftp_bruteforce.py
```

The script uses the local password wordlist for the intentionally configured lab account.

The wordlist itself is excluded from Git tracking.

---

# 🔒 `.gitignore`

Sensitive/local files are excluded from the repository.

Current `.gitignore` includes:

```gitignore
passwords.txt
```

This prevents the local password wordlist from being accidentally uploaded to GitHub.

---

# ⚠️ Security & Ethical Considerations

This project was designed as a **local cybersecurity lab**.

The techniques demonstrated here can be used for legitimate security testing, but they can also be abused.

Only perform:

- Port scanning
- Authentication testing
- Brute-force testing
- Packet inspection

against systems that you own or have explicit authorization to test.

Do not use the scripts against public servers, university infrastructure, company infrastructure, or other people's systems without permission.

---

# 🎯 What I Learned

Through this project, I moved from simply using cybersecurity tools to understanding what happens underneath them.

The main learning progression was:

```text
Networking
    ↓
Sockets
    ↓
TCP Connections
    ↓
Port Scanning
    ↓
FTP Protocol
    ↓
Authentication
    ↓
Automated Password Testing
    ↓
Packet Capture
    ↓
Docker Networking
```

The project helped connect several concepts that are often learned separately:

**Python + Networking + Linux + Docker + Cybersecurity + Wireshark**

---

# 🔮 Future Improvements

Possible improvements for this project include:

- Add FTP service/banner enumeration.
- Add configurable target IP and port arguments.
- Add command-line arguments using `argparse`.
- Improve error handling and logging.
- Add scan result reporting.
- Add configurable wordlists.
- Add connection-rate limiting.
- Compare FTP with FTPS/SFTP.
- Automate Wireshark/tshark packet analysis.
- Add a Docker Compose configuration for easier lab deployment.
- Add a dedicated defensive-analysis section.
- Add unit tests for the Python components.

---

# 📌 Project Status

**Status:** Completed basic FTP security lab

The project currently demonstrates:

```text
✅ Docker-based FTP lab
✅ FTP port connectivity testing
✅ TCP Connect scanning
✅ SYN scanning
✅ FTP authentication
✅ Controlled password testing
✅ Wireshark traffic analysis
✅ Docker networking and port mapping
✅ Git/GitHub project management
```

---

# 👨‍💻 Author

**Akash Maurya**

Cybersecurity / Computer Science Student

This project was created as a hands-on learning exercise to understand network security, Python socket programming, FTP security, Docker networking, and basic penetration-testing concepts.

---

## ⚠️ Disclaimer

This repository is provided for **educational and authorized security-testing purposes only**.

The author does not encourage unauthorized scanning, credential attacks, or exploitation of systems that you do not own or have explicit permission to test.
