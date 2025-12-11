import socket

def start_server():
    host = 'localhost'
    port = 5000

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind((host, port))
            s.listen()
            print(f"Server listening on {host}:{port}")
            
            conn, addr = s.accept()
            with conn:
                print("Connected by", {addr})
                data = conn.recv(1024)
                if data:
                    print("Received:", data.decode())
                    conn.sendall(b"Server received your message.")
        except Exception as e:
            print("Error:", e)
            
if __name__ == '__main__':
    start_server()