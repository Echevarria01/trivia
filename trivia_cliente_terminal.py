import socket
import threading
import os
import time

# ---------------- COLORES ----------------
RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
WHITE = "\033[97m"

# ------------ FUNCIONES UTILES ------------
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def banner(text):
    print(BLUE + "╔" + "═" * 58 + "╗" + RESET)
    print(BLUE + "║" + RESET + text.center(58) + BLUE + "║" + RESET)
    print(BLUE + "╚" + "═" * 58 + "╝" + RESET)

# -------------- CLIENTE SOCKET ------------
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("127.0.0.1", 5000))

current_question = ""
options = []
scoreboard_text = ""

# ---------- ESCUCHAR MENSAJES DEL SERVER ---------
def listen_server():
    global current_question, options, scoreboard_text

    while True:
        try:
            msg = sock.recv(4096).decode()

            if not msg:
                break

            if msg.startswith("PREGUNTA"):
                lines = msg.split("\n")
                current_question = lines[1].strip()

                # LIMPIAR A) / B) / C) / D)
                raw_opts = [lines[3].strip(), lines[4].strip(), lines[5].strip(), lines[6].strip()]
                options = [opt[3:].strip() for opt in raw_opts]  # elimina "A) "

                draw_screen()

            elif msg.startswith("SCOREBOARD"):
                scoreboard_text = msg
                draw_screen()

            else:
                print(msg)

        except:
            break


# ------------------- DIBUJAR UI ------------------
def draw_screen():
    clear()
    banner(" TRIVIA MULTIJUGADOR ")

    if current_question:
        print(BLUE + "╔" + "═" * 58 + "╗" + RESET)

        line1 = "║ Pregunta:"
        print(BLUE + line1 + " " * (60 - len(line1)) + "║" + RESET)

        line2 = f"║ {current_question}"
        print(BLUE + line2 + " " * (60 - len(line2)) + "║" + RESET)

        print(BLUE + "║" + " " * 58 + "║" + RESET)

        title = "║ Opciones:"
        print(BLUE + title + " " * (60 - len(title)) + "║" + RESET)

        letters = ["A", "B", "C", "D"]
        for i, opt in enumerate(options):
            row = f"║   [{letters[i]}] {opt}"
            print(BLUE + row + " " * (60 - len(row)) + "║" + RESET)

        print(BLUE + "╚" + "═" * 58 + "╝" + RESET)
        print("\nElegí una opción (A/B/C/D):")

    if scoreboard_text:
        print("\n" + BLUE + BOLD + "=== SCOREBOARD ===" + RESET)
        print(GREEN + scoreboard_text + RESET)


# ------------------- MAIN ------------------------
def main():
    threading.Thread(target=listen_server, daemon=True).start()

    clear()
    banner(" INGRESAR NOMBRE ")

    name = input(CYAN + "Tu nombre: " + RESET)
    sock.send(name.encode())

    print(GREEN + "Esperando preguntas..." + RESET)
    time.sleep(1)

    while True:
        ans = input("").strip().upper()
        if ans in ["A", "B", "C", "D"]:
            sock.send(ans.encode())
        else:
            print(RED + "Opción inválida. Solo A/B/C/D." + RESET)


if __name__ == "__main__":
    main()
