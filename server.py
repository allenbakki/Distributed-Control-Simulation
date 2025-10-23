import socket
import threading
import time

# Motor parameters (simplified)
J = 0.01   # inertia
B = 0.1    # damping
Kt = 0.01  # torque constant
Tl = 0.1   # load torque
omega = 0.0  # motor speed

HOST = '127.0.0.1'
PORT = 5050

def handle_client(conn, addr):
    global omega
    print(f"[CONNECTED] Client connected from {addr}")
    while True:
        try:
            data = conn.recv(1024).decode()
            if not data:
                break
            u = float(data)  # control input
            # Simple discrete update of motor speed
            omega_dot = (Kt * u - B * omega - Tl) / J
            omega += 0.01 * omega_dot
            # send back current speed
            conn.send(str(omega).encode())
            time.sleep(0.01)
        except:
            break
    conn.close()
    print(f"[DISCONNECTED] Client {addr} closed connection.")

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[SERVER] Listening on {HOST}:{PORT}")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    main()
