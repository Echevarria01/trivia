import socket
import threading
import random

# ------------- COLORES -------------
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

# ------------- PREGUNTAS (SOLO 5) -------------
questions = [
    {
        "q": "¿Cuál es la capital de Francia?",
        "options": ["A) Madrid", "B) París", "C) Roma", "D) Berlín"],
        "answer": "B"
    },
    {
        "q": "¿Cuántos planetas tiene el sistema solar?",
        "options": ["A) 7", "B) 8", "C) 9", "D) 6"],
        "answer": "B"
    },
    {
        "q": "¿Quién pintó La Mona Lisa?",
        "options": ["A) Van Gogh", "B) Da Vinci", "C) Miguel Ángel", "D) Picasso"],
        "answer": "B"
    },
    {
        "q": "¿En qué año llegó el hombre a la Luna?",
        "options": ["A) 1969", "B) 1975", "C) 1959", "D) 1982"],
        "answer": "A"
    },
    {
        "q": "¿Cuál es el océano más grande del mundo?",
        "options": ["A) Índico", "B) Pacífico", "C) Atlántico", "D) Ártico"],
        "answer": "B"
    }
]

random.shuffle(questions)

players = {}
lock = threading.Lock()
finished_players = 0


def broadcast(msg):
    for p in players.values():
        p["conn"].send(msg.encode())


# ------------- MANEJO DE CADA JUGADOR -------------
def handle_player(conn, addr):
    global finished_players

    conn.send("Bienvenido a la trivia! Ingresá tu nombre:\n".encode())
    name = conn.recv(1024).decode().strip()

    with lock:
        players[name] = {"conn": conn, "score": 0}

    conn.send(f"Hola {name}! Esperá que comience la partida...\n".encode())

    # ——— PREGUNTAS ——— #
    for q in questions:

        # FORMATO PERFECTO PARA EL CLIENTE
        msg = (
            "PREGUNTA\n"
            f"{q['q']}\n"
            "OPCIONES\n"
            f"{q['options'][0]}\n"
            f"{q['options'][1]}\n"
            f"{q['options'][2]}\n"
            f"{q['options'][3]}\n"
        )

        conn.send(msg.encode())

        answer = conn.recv(1024).decode().strip().upper()

        with lock:
            if answer == q["answer"]:
                players[name]["score"] += 1
                conn.send("Correcto!\n".encode())
            else:
                conn.send(f"Incorrecto! La respuesta era {q['answer']}\n".encode())

        # Scoreboard parcial
        sb = "SCOREBOARD\n"
        for n, p in players.items():
            sb += f"{n}: {p['score']} pts\n"
        broadcast(sb)

    with lock:
        finished_players += 1

    conn.send("Terminaste! Esperá a los demás...\n".encode())

    while True:
        with lock:
            if finished_players == len(players):
                break

    # ——— GANADOR ——— #
    with lock:
        max_score = max(p["score"] for p in players.values())
        winners = [n for n, p in players.items() if p["score"] == max_score]

    if len(winners) == 1:
        end_msg = f"GANADOR: {winners[0]} con {max_score} puntos!\n"
    else:
        end_msg = f"EMPATE entre: {', '.join(winners)} con {max_score} puntos!\n"

    broadcast(end_msg)

    conn.send("Gracias por jugar! Cerrando conexión...\n".encode())
    conn.close()


# ------------- SERVIDOR PRINCIPAL -------------
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 5000))
    server.listen()

    print("🎮 Servidor iniciado en puerto 5000...")

    while True:
        conn, addr = server.accept()
        print(f"Jugador conectado: {addr}")
        threading.Thread(target=handle_player, args=(conn, addr)).start()


start_server()
