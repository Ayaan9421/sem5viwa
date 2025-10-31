import socket

def udp_client():
    server_host = "localhost"
    server_port = 65432
    message = "Hello, UDP Server!"

    # Create UDP socket
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        # Send message to server
        client_socket.sendto(message.encode(), (server_host, server_port))
        print(f"Sent: {message}")

        # Wait for server response
        data, server = client_socket.recvfrom(1024)
        response = data.decode()
        print(f"Received from server: {response}")

if __name__ == "__main__":
    udp_client()
