import socket

def udp_server():
    host = "localhost"
    port = 65432

    # Create UDP socket
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
        server_socket.bind((host, port))
        print("UDP Server is running...")

        while True:
            # Receive data from client
            data, client_address = server_socket.recvfrom(1024)
            message = data.decode()
            print(f"Received from {client_address}: {message}")

            # Echo message back to client
            server_socket.sendto(data, client_address)

if __name__ == "__main__":
    udp_server()
