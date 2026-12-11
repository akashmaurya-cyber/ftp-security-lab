# FTP Security Lab

A hands-on cybersecurity lab project built in Python to explore basic network scanning, TCP connectivity, FTP authentication, and password-based security testing in an isolated lab environment.

## Project Overview

This project contains several Python scripts developed while learning fundamental network security concepts.

The main workflow involved:

1. Scanning a target for open TCP ports
2. Identifying an accessible FTP service
3. Establishing a connection with the FTP service
4. Testing FTP authentication using a small lab wordlist
5. Observing network traffic during the process

The project was performed in a controlled lab environment for educational purposes.

## Files

| File | Description |
|---|---|
| `1.py` | Basic Python experimentation/script |
| `connect_scanner.py` | TCP connection-based port scanner |
| `syn_scanner.py` | SYN-based port scanning experiment |
| `ftp_login.py` | FTP authentication testing |
| `ftp_bruteforce.py` | FTP password-testing automation for the lab |
| `.gitignore` | Prevents sensitive/local files such as password lists from being committed |

## Technologies Used

- Python 3
- Linux / Kali Linux
- TCP/IP networking
- FTP
- Python socket programming
- Network security fundamentals
- Git & GitHub

## Concepts Practiced

- TCP ports and services
- Socket programming
- Port scanning
- TCP connection establishment
- SYN scanning
- FTP protocol
- Authentication
- Basic password testing
- Network traffic analysis
- Git version control

## Running the Scripts

Clone the repository:

```bash
git clone https://github.com/akashmaurya-cyber/ftp-security-lab.git
cd ftp-security-lab
```

Run a script with Python 3:

```bash
python3 connect_scanner.py
```

For the FTP-related scripts, provide only a target that you own or are explicitly authorized to test.

## Ethical Use

This project is intended strictly for cybersecurity education and authorized laboratory environments.

Do not use these scripts to scan, attack, or attempt unauthorized access to systems, networks, or accounts.

Only perform security testing against systems for which you have explicit permission.

## Learning Outcome

This project helped me understand how Python can interact directly with network services and how basic security-testing workflows operate at the network and application layers.

It also provided practical experience with Linux, Python socket programming, FTP, network scanning, and Git-based project management.
