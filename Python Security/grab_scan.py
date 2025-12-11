from utils import timefunc
from port_scanner import Scanner
from grabber import Grabber

@timefunc
def main():
    ip = 'localhost'
    scanner = Scanner(ip)
    scanner.scan(1, 1001)
    scanner.write('./open_ports')
    for port in scanner.open_ports:
        try:
            grabber = Grabber(ip, port)
            data = grabber.read()
            print(f"Data from {ip}:{port} - {data}")
            grabber.close()
        except Exception as e:
            print("Error", e)


if __name__ == '__main__':
    main()