import socket
import threading

HOST = '127.0.0.1'
PORT = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#server.setsocket(socket.SOL_SOCKET,socket.SO_REUSEADDR, 1 )
server.bind((HOST, PORT))
server.listen()

clients = []

print(f"✅ Server started at {HOST}:{PORT}")

def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            clients.remove(client)

def handle_client(client, addr):
    print(f"🔌 Connected with {addr}")
    while True:
        try:
            message = client.recv(65536)
            if message:
                broadcast(message)
            else:
                break
        except:
            break
    client.close()
    if client in clients:
        clients.remove(client)

while True:
    client, addr = server.accept()
    clients.append(client)
    thread = threading.Thread(target=handle_client, args=(client, addr))
    thread.start()