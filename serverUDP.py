import socket
import random

HOST = '127.0.0.1'
PORT = 5005


server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

print(f"Servidor UDP rodando em {HOST}:{PORT}")

while True:
    data, addr = server_socket.recvfrom(1024)
    mensagem = data.decode()

    valor_str, moeda = mensagem.split()
    valor = float(valor_str.replace("R$", "").replace(",", "."))

    cotacao = random.uniform(4.5, 6.0)  

    convertido = valor / cotacao
    resposta = f"Cotação atual: {cotacao:.2f} | {valor_str} = {moeda} {convertido:.2f}"

    server_socket.sendto(resposta.encode(), addr)
    print(f"Atendeu {addr}: {mensagem} -> {resposta}")
