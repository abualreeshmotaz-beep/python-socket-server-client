import socket


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("127.0.0.1", 12345))
server_socket.listen(1)

print(" Server is listening on port 12345...")

conn, addr = server_socket.accept()
print(" Connected by", addr)

while True:
    data = conn.recv(1024)
    if not data:
        break
    print(" Received:", data.decode())
    conn.send(b"Hello from server!")  
conn.close()
server_socket.close()