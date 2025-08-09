# receiver.py
import socket

IP = "127.0.0.1"
PORT = 9999
buf = 1
pkts = 1

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((IP, PORT))
    print(f"Ascolto su {IP}:{PORT} (Ctrl+C per uscire)")
    try:
        while True:
            data, addr = s.recvfrom(65535)
            pkts += 1
            buf += len(data)
            if pkts % 10 == 0:
                print(f"Ricevuti {pkts} pacchetti, {buf} byte totali (ultimo da {addr})")
    except KeyboardInterrupt:
        print(f"\nTotale: {pkts} pacchetti, {buf} byte")
