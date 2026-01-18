import socket
import threading

host = socket.gethostbyname("scanme.nmap.org")

def scan_port(port):
    # print("scannning port", port)
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)
    conn = s.connect_ex((host, port))
    if not conn:
        print(f"port {port} is open")
    s.close()

for i in range(1, 65535):
    scan_thread = threading.Thread(target=scan_port, args=[i])
    scan_thread.start()