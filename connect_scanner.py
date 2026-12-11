import  socket 
def scan_port(ip,port):
  s=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  s.settimeout(1)
  result=s.connect_ex((ip, port))
  s.close()
  
  if result == 0:
      return True
  else:
      return False
      
      
target_ip="172.17.0.2"

for port in range(1,101):
  if scan_port(target_ip, port):
     print(f"Port {port} is open")
           
      
          
