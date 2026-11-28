import socket
import unittest
from unittest.mock import patch
from port_checker import check_port, main

class PortCheckerTests(unittest.TestCase):
    def test_open(self):
        with socket.socket() as server:
            server.bind(("127.0.0.1", 0))
            server.listen(1)
            self.assertEqual(check_port("127.0.0.1", server.getsockname()[1]), "OPEN")

    def test_closed(self):
        with patch("socket.create_connection", side_effect=ConnectionRefusedError):
            self.assertEqual(check_port("127.0.0.1", 12345), "CLOSED")

    def test_timeout(self):
        with patch("socket.create_connection", side_effect=TimeoutError):
            self.assertEqual(check_port("127.0.0.1", 12345), "FILTERED OR UNREACHABLE")

    def test_dns_error(self):
        with patch("socket.create_connection", side_effect=socket.gaierror):
            self.assertEqual(check_port("invalid.example", 80), "INVALID HOSTNAME")

    def test_network_error(self):
        with patch("socket.create_connection", side_effect=OSError("unreachable")):
            self.assertTrue(check_port("127.0.0.1", 80).startswith("CONNECTION ERROR"))

    def test_invalid_port(self):
        with patch("builtins.input", side_effect=["localhost", "65536"]), patch("builtins.print") as output:
            main()
            output.assert_called_with("Invalid port! Enter a number from 1 to 65535.")

    def test_non_numeric_port(self):
        with patch("builtins.input", side_effect=["localhost", "abc"]), patch("builtins.print") as output:
            main()
            output.assert_called_with("Invalid input! Enter a valid port number.")

    def test_empty_host(self):
        with patch("builtins.input", side_effect=["", "80"]), patch("builtins.print") as output:
            main()
            output.assert_called_with("Hostname cannot be empty.")

if __name__ == "__main__":
    unittest.main()
