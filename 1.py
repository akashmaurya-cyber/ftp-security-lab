import socket
s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1)
result=s.connect_ex(("172.17.0.2", 21))
print(result)
