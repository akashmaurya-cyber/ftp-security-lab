from scapy.all import IP, TCP, sr1

def syn_scan(ip, port):
    packet=IP(dst=ip)/TCP(dport=port, flags="S")
    response=sr1(packet, timeout=1, verbose=0)

    if response is None:
        return "filtered"
    elif response[TCP].flags == "SA":
        rst_packet = IP(dst=ip) / TCP(dport=port, flags="R")
        sr1(rst_packet, timeout=1, verbose=0)
        return "open"
    elif response[TCP].flags == "RA":
        return "closed"
    else:
        return "unknown"
        
target_ip = "172.17.0.2"
target_ip = "172.17.0.2"

for port in range(1, 101):
    result = syn_scan(target_ip, port)
    if result == "open":
        print(f"Port {port} is open")       
