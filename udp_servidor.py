import socket 

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 9999))
print("Servidor UDP escutando na porta 9999...")

while True:
    dados, endereco = s.recvfrom(1024)
    s.sendto(b"oi", endereco)