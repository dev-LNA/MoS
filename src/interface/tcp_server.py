import socket
from PyQt6.QtCore import QObject, pyqtSignal

#   Host Parameter:
#   '127.0.0.1' or 'localhost': The server will only be visible to other processes on the same machine.
#   '0.0.0.0': The server will listen on all available network interfaces (WiFi, Ethernet, etc.), making it accessible to other devices on the network.
#   '' (Empty String): Shorthand for INADDR_ANY, similar to 0.0.0.0, it allows connections from any interface.
#   Specific IP (e.g., '192.168.1.15'): Only listens on that specific network interface. 

class TCPServer(QObject):
    """A simple TCP server that listens for incoming connections.
    
    Host Parameter:
        - '127.0.0.1' or 'localhost': The server will only be visible to other processes on the same machine.
        - '0.0.0.0': The server will listen on all available network interfaces (WiFi, Ethernet, etc.), making it accessible to other devices on the network.
        - '' (Empty String): Shorthand for INADDR_ANY, similar to 0.0.0.0, it allows connections from any interface.
        - Specific IP (e.g., '192.168.1.15'): Only listens on that specific network interface. 

    """

    signal_running = pyqtSignal(bool)

    def __init__(self, host='localhost', port: int = 5002, timeout: float = 1.0):
        super(TCPServer, self).__init__()
        self.host: str = host
        self.port: int = port

        self._stop_server = False
        self._connected = False
        self._running = False
        self._timeout = timeout
        
        self.server_socket: socket.socket = None

        self.running = False    # Emits initial state
        
        
    
    @property
    def stop_server(self):
        return self._stop_server
    @stop_server.setter
    def stop_server(self, value: bool):
        self._stop_server = value
        
    @property
    def connected(self):
        return self._connected
    @connected.setter
    def connected(self, value: bool):
        self._connected = value

    @property
    def running(self):
        return self._running
    @running.setter
    def running(self, value: bool):
        self._running = value
        self.signal_running.emit(value)

    def run(self):
        self.running = True
        self.stop_server = False

        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        self.server_socket.bind(('localhost', int(self.port)))

        self.server_socket.settimeout(self._timeout)  # Set a timeout for the accept() method to allow periodic checks for stop_server

        # Maximum number of queued connections is set to 1 for simplicity
        self.server_socket.listen(1)   

        print(f"[+] TCP Server is listening on {self.host}:{self.port}...")      

        
        while not self._stop_server:
            try:
                client_socket, addr = self.server_socket.accept()
                print(f"[*] Accepted connection from: {addr[0]}:{addr[1]}")
                self.connected = True

                client_socket.settimeout(self._timeout)
                request = client_socket.recv(1024).decode('utf-8').replace("\x00", "")    
                print(f"[*] Received: {request}") 

                if request == "MST":
                    client_socket.send('0\x00'.encode())

                
            except socket.timeout:
                if not self._stop_server:
                    if self.connected:
                        print(f" Timeout: No message received from {addr} after {self._timeout} seconds. Resetting communication...")
                        self.connected = False
                    else:
                        print("Waiting for connections...")
                continue

        print("Closing connection")
        self.running = False
        self.server_socket.close()