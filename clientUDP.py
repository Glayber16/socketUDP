import socket

HOST = '127.0.0.1'
PORT = 5005

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    valor = input("Digite o valor em reais (ex: R$ 10): ")
    moeda = input("Digite a moeda desejada (ex: dolar): ")

    mensagem = f"{valor} {moeda}"
    client_socket.sendto(mensagem.encode(), (HOST, PORT))

    data, _ = client_socket.recvfrom(1024)
    print("Resposta do servidor:", data.decode())
    print("-" * 50)
