import socket
import select

LISTEN_HOST = '0.0.0.0'
LISTEN_PORT = 8899
SERVER_NAME = "WRLD WIDE THREAT SESSION"

def start_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((LISTEN_HOST, LISTEN_PORT))
    print(f"[{SERVER_NAME}] Server started on port {LISTEN_PORT}...")
    clients = set()
    while True:
        r, _, _ = select.select([sock], [], [], 1.0)
        if sock in r:
            data, addr = sock.recvfrom(4096)
            if addr not in clients:
                clients.add(addr)
            for client in list(clients):
                if client != addr:
                    try:
                        sock.sendto(data, client)
                    except Exception:
                        clients.remove(client)

if __name__ == '__main__':
    start_server()
