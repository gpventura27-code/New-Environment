import socket

def start_client():
    target_host = '127.0.0.1'
    target_port = 5000

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((target_host, target_port))
            s.sendall(b"Hello from Client")
            data = s.recv(1024)
            print("Received from server:", data.decode())
    except ConnectionRefusedError:
        print("Connection failed: Server is likely offline.")
    except Exception as e:
        print("An error occurred:", e) 

if __name__ == '__main__':
    start_client()