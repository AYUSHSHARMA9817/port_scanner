import socket
from concurrent.futures import ThreadPoolExecutor
import threading

host = socket.gethostbyname(input("Enter the host: "))
start = 1
end = 65535
th = int(input("Enter the number of threads(Default Best 4000): "))
# Thread-safe printing
print_lock = threading.Lock()

def scan(port):
    try:
        obj = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        obj.settimeout(1)  # Reduced from 5 seconds
        result = obj.connect_ex((host, port))
        if result == 0:
            with print_lock:
                print(f"Port {port} is OPEN")
        obj.close()
    except Exception as e:
        pass

# Use ThreadPoolExecutor to limit concurrent threads
with ThreadPoolExecutor(max_workers=th) as executor:
    executor.map(scan, range(start, end + 1))

print("Scan complete!")
