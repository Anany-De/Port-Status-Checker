# Port Status Checker

A Python command-line tool for checking whether a TCP port is open or closed.

## Features
- Hostname and IP address input
- Port validation (1–65535)
- Connection timeout and error handling
- No third-party dependencies

## Usage
Requires Python 3.10 or newer.

```bash
git clone https://github.com/Anany-De/Port-Status-Checker.git
cd Port-Status-Checker
python port_checker.py
```

Enter a hostname or IP address and port number when prompted.

## Status meanings
- OPEN: TCP connection succeeded.
- CLOSED: Connection was refused.
- FILTERED OR UNREACHABLE: Connection timed out.
- INVALID HOSTNAME: Name resolution failed.
- CONNECTION ERROR: Other network error.

## Testing
```bash
python -m unittest discover -v
```

For a manual local test, start `python -m http.server 8080 --bind 127.0.0.1` in another terminal and check 127.0.0.1 port 8080. Stop the server and repeat.

## Limitations
TCP only; three-second timeout per connection attempt. A timeout does not prove a port is closed. Only test systems you own or have permission to test.
