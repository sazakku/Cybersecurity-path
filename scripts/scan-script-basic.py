import socket
import threading
from queue import Queue

# -------- CONFIG --------
TARGET_IP = "192.168.1.1"   # IP objetivo
START_PORT = 1
END_PORT = 1024
THREADS = 100
TIMEOUT = 1
# ------------------------

print_lock = threading.Lock()
q = Queue()

def scan_port(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(TIMEOUT)
        result = sock.connect_ex((TARGET_IP, port))
        if result == 0:
            with print_lock:
                print(f"[+] Puerto abierto: {port}")
        sock.close()
    except Exception:
        pass

def worker():
    while not q.empty():
        port = q.get()
        scan_port(port)
        q.task_done()

def main():
    print(f"\n[*] Escaneando {TARGET_IP} (puertos {START_PORT}-{END_PORT})\n")

    for port in range(START_PORT, END_PORT + 1):
        q.put(port)

    for _ in range(THREADS):
        t = threading.Thread(target=worker)
        t.daemon = True
        t.start()

    q.join()
    print("\n[*] Escaneo finalizado")

if __name__ == "__main__":
    main()

