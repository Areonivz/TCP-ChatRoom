import socket
import threading

HOST = '127.0.0.1'
PORT = 9090
connections = []

def handleConnections(comm_sock):
    try:
        while True:
            message = comm_sock.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"Message from client is: {message}")
            for sock in connections:
                try:
                    sock.send(message.encode())
                except:
                    continue
    except:
        print(f"{comm_sock} disconnected")
    finally:
        if comm_sock in connections:
            connections.remove(comm_sock)
        comm_sock.close()



if __name__ == '__main__':
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    while True:
        communication_socket, address = server.accept()
        print(f"Connected to {address}")
        connections.append(communication_socket)
        t = threading.Thread(target=handleConnections, args=(communication_socket, ))
        t.start()
