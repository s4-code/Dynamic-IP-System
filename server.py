import socket


ip = "127.0.0.1"
port = 5000

def start_server():
    server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server.bind((ip,port))
    server.listen()
    print("server is listining..")
    while True:
        client , address = server.accept()
        data = client.recv(50000)
        break
    while True:
        client , address = server.accept()
        print(client.recv(50000).decode())
        while True:
            while True:
                command = input("cmd > ")
                if command == "exit":
                    break
                client.sendall(command.encode())
                print(client.recv(50000).decode())


if __name__ == "__main__":
    start_server()