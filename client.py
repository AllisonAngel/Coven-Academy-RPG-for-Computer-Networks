import socket

HOST = "127.0.0.1"
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Intro
message = client.recv(4096).decode()
print(message)

choice = input("> ")
client.send(choice.encode())

# Welcome/starting area
message = client.recv(4096).decode()
print(message)

# Main game loop
while True:

    command = input("> ")

    client.send(command.encode())

    if command.upper() == "QUIT":
        break

    response = client.recv(4096).decode()
    print(response)

client.close()