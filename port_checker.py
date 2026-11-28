import socket

def check_port(host, port):
    try:
        with socket.create_connection((host, port), timeout=3):
            return "OPEN"
    except ConnectionRefusedError:
        return "CLOSED"
    except TimeoutError:
        return "FILTERED OR UNREACHABLE"
    except socket.gaierror:
        return "INVALID HOSTNAME"
    except OSError as error:
        return f"CONNECTION ERROR: {error}"

def main():
    host = input("Enter IP address or hostname: ").strip()
    try:
        port = int(input("Enter port number: "))
        if not 1 <= port <= 65535:
            print("Invalid port! Enter a number from 1 to 65535.")
            return
        if not host:
            print("Hostname cannot be empty.")
            return
        print(f"Target System : {host}")
        print(f"Port Number   : {port}")
        print(f"Port Status   : {check_port(host, port)}")
    except ValueError:
        print("Invalid input! Enter a valid port number.")

if __name__ == "__main__":
    main()
