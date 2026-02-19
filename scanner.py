import socket
import argparse
from concurrent.futures import ThreadPoolExecutor

# ===== Escanear un puerto =====
def scan_port(target, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN]  Puerto {port}")

    s.close()


# ===== Escaneo principal =====
def start_scan(target, start_port, end_port, threads):
    print(f"\nEscaneando {target} desde {start_port} hasta {end_port}...\n")

    with ThreadPoolExecutor(max_workers=threads) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_port, target, port)


# ===== Argumentos de consola =====
parser = argparse.ArgumentParser(description="Python Port Scanner PRO")

parser.add_argument("target", help="IP o dominio objetivo")
parser.add_argument("-s", "--start", type=int, default=1)
parser.add_argument("-e", "--end", type=int, default=1024)
parser.add_argument("-t", "--threads", type=int, default=100)

args = parser.parse_args()

start_scan(args.target, args.start, args.end, args.threads)
