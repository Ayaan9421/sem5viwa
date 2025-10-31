import socket

def main():
    host = 'localhost'
    port = 65432  # Port number for the server

    # Create a TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((host, port))
        server_socket.listen()

        print(f"Server is listening on port {port}")

        while True:
            client_socket, client_address = server_socket.accept()
            print(f"New client connected: {client_address[0]}")

            with client_socket:
                # Receive message from client
                message = client_socket.recv(1024).decode()
                print(f"Received: {message}")

                # Send response to client
                response = f"Echo: {message}"
                client_socket.sendall(response.encode())

if __name__ == "__main__":
    main()
