import socket
import time
import matplotlib.pyplot as plt

HOST = '127.0.0.1'
PORT = 5000

# PID parameters
Kp, Ki, Kd = 0.8, 0.1, 0.05
ref = 100.0  # desired speed (rad/s)
integral = 0
prev_error = 0

omega_log = []
time_log = []

def pid_control(error, prev_error, integral):
    derivative = error - prev_error
    integral += error
    u = Kp * error + Ki * integral + Kd * derivative
    return u, integral

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    start = time.time()
    while time.time() - start < 10:  # run for 10 seconds
        # Receive motor speed from server
        data = s.recv(1024).decode()
        if not data:
         continue  # skip empty messages
         omega = float(data)

        error = ref - omega
        u, integral = pid_control(error, prev_error, integral)
        prev_error = error

        s.send(str(u).encode())

        omega_log.append(omega)
        time_log.append(time.time() - start)

        time.sleep(0.01)

plt.plot(time_log, omega_log)
plt.xlabel('Time (s)')
plt.ylabel('Motor Speed (rad/s)')
plt.title('Distributed Control Simulation - PID Motor Speed')
plt.grid(True)
plt.show()
