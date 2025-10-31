import socket

def main():
    host = 'localhost'  # Server address
    port = 65432        # Server port

    # Create a TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((host, port))

        # Message to send
        message = "Hello, TCP Server!"
        client_socket.sendall(message.encode())
        print(f"Sent: {message}")

        # Receive response from the server
        response = client_socket.recv(1024).decode()
        print(f"Received from server: {response}")

if __name__ == "__main__":
    main()
