import socket
import threading

def recibir(sock):
    while True:
        try:
            data = sock.recv(1024).decode()
            if not data:
                break
            print("\n" + data)
        except:
            break

def enviar(sock):
    while True:
        try:
            msg = input()
            sock.send(msg.encode())
        except:
            break

def main():
    host = "127.0.0.1"
    port = 6000

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))

    nombre = input("Ingresa tu nombre: ")
    sock.send(nombre.encode())

    print("\n🎮 Esperando a que empiece la trivia...\n")

    hilo_r = threading.Thread(target=recibir, args=(sock,))
    hilo_e = threading.Thread(target=enviar, args=(sock,))

    hilo_r.start()
    hilo_e.start()

if __name__ == "__main__":
    main()
