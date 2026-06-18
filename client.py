import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("127.0.0.1", 12345))

sock.send(b"Hello from client!")  
response = sock.recv(1024)
print("Server replied:", response.decode())

sock.close()
