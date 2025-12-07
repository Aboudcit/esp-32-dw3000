import socket

HOST = "0.0.0.0"      # listen on all interfaces
PORT = 7007           # must match ESP32

server_running = True


def wifi_server():
    """Simple TCP server to receive and print raw data from ESP32"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"Server listening on {HOST}:{PORT}")

        while server_running:
            try:
                conn, addr = s.accept()
                with conn:
                    print(f"Connected by {addr}")
                    while server_running:
                        try:
                            data = conn.recv(1024)
                            if not data:
                                break
                            decoded = data.decode("utf-8", errors="ignore").strip()
                            print(decoded)
                        except ConnectionResetError:
                            print("Client disconnected")
                            break
            except OSError as e:
                if server_running:
                    print(f"Server error: {e}")
                break


if __name__ == "__main__":
    try:
        wifi_server()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server_running = False
