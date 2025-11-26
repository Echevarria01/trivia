import socket
import threading
import time

clientes = {}      # {conn: nombre}
puntajes = {}       # {nombre: puntos}

preguntas = [
    ("¿Cuál es la capital de Francia?", "paris"),
    ("¿Cuál es el río más largo del mundo?", "nilo"),
    ("¿Cuántos planetas tiene el sistema solar?", "8"),
    ("¿Cuál es el planeta más grande?", "jupiter"),
    ("¿Quién pintó La Mona Lisa?", "da vinci"),
    ("¿Dónde se originaron los Juegos Olímpicos?", "grecia"),
    ("¿Cuál es el océano más grande?", "pacifico"),
    ("¿En qué país nació Lionel Messi?", "argentina"),
    ("¿Cuál es la capital de Japón?", "tokio"),
    ("¿Qué gas necesitan las plantas para realizar la fotosíntesis?", "dioxido de carbono"),

    ("¿Qué animal es conocido como el rey de la selva?", "leon"),
    ("¿Cuál es el metal más ligero?", "litio"),
    ("¿Cuántos lados tiene un hexágono?", "6"),
    ("¿Qué país inventó la pizza?", "italia"),
    ("¿Cuál es la montaña más alta del mundo?", "everest"),
    ("¿En qué continente está Egipto?", "africa"),
    ("¿Cuántos huesos tiene el cuerpo humano adulto?", "206"),
    ("¿Cuál es el idioma más hablado del mundo?", "ingles"),
    ("¿Qué país ganó el mundial 2022?", "argentina"),
    ("¿Cuál es la capital de Canadá?", "ottawa"),

    ("¿Qué vitamina se obtiene del sol?", "d"),
    ("¿Cuál es el animal terrestre más rápido?", "guepardo"),
    ("¿Qué planeta es conocido como el planeta rojo?", "marte"),
    ("¿Quién escribió Don Quijote de la Mancha?", "cervantes"),
    ("¿Cuál es la moneda de Japón?", "yen"),
    ("¿Qué instrumento tiene teclas blancas y negras?", "piano"),
    ("¿Cuál es el país más grande del mundo?", "rusia"),
    ("¿Cuántos días tiene un año bisiesto?", "366"),
    ("¿Dónde se encuentra la Torre Eiffel?", "paris"),
    ("¿Cuál es el océano más pequeño?", "artico"),

    ("¿Qué animal pone huevos?", "ave"),
    ("¿Quién descubrió América?", "colon"),
    ("¿Cuál es el primer número primo?", "2"),
    ("¿Qué gas respiramos para vivir?", "oxigeno"),
    ("¿Cuál es el país con más habitantes?", "china"),
    ("¿Cuál es el idioma oficial de Brasil?", "portugues"),
    ("¿Qué país tiene forma de bota?", "italia"),
    ("¿Cuál es el metal más caro del mundo?", "rodio"),
    ("¿Qué animal tiene la trompa más grande?", "elefante"),
    ("¿Qué insecto produce miel?", "abeja"),

    ("¿Cuál es el país más pequeño del mundo?", "vaticano"),
    ("¿Cuántos colores tiene el arcoíris?", "7"),
    ("¿Cuál es la capital de Alemania?", "berlin"),
    ("¿Qué deporte practica Roger Federer?", "tenis"),
    ("¿En qué país está el Taj Mahal?", "india"),
    ("¿Cuál es la capital de Australia?", "canberra"),
    ("¿Qué instrumento mide la temperatura?", "termometro"),
    ("¿Cuál es el hueso más largo del cuerpo humano?", "femur"),
    ("¿Qué planeta tiene anillos visibles?", "saturno"),
    ("¿Cuál es la capital de España?", "madrid"),

    ("¿Qué país inventó el sushi?", "japon"),
    ("¿Cuál es la capital de Portugal?", "lisboa"),
    ("¿Qué científico propuso la teoría de la relatividad?", "einstein"),
    ("¿Qué animal vive en colonias y produce hormigueros?", "hormiga"),
    ("¿Cuál es el continente más poblado?", "asia"),
    ("¿Cuál es la capital de México?", "ciudad de mexico"),
    ("¿Qué deporte se juega con un bate y una pelota pequeña?", "beisbol"),
    ("¿Cuántas patas tiene una araña?", "8"),
    ("¿Cómo se llama el satélite natural de la Tierra?", "luna"),
    ("¿Cuál es la capital de Italia?", "roma"),

    ("¿Qué instrumento mide los sismos?", "sismografo"),
    ("¿Cuál es el órgano más grande del cuerpo humano?", "piel"),
    ("¿Qué país ganó el mundial 2014?", "alemania"),
    ("¿Cuál es la capital de Perú?", "lima"),
    ("¿Qué gas hace flotar a los globos?", "helio"),
    ("¿Cuál es el país más frío del mundo?", "rusia"),
    ("¿Qué músico compuso Para Elisa?", "beethoven"),
    ("¿Qué ciudad nunca duerme?", "nueva york"),
    ("¿Cuál es la capital de Rusia?", "moscu"),
    ("¿Qué planeta está más cerca del sol?", "mercurio"),

    ("¿Cuál es la capital de Colombia?", "bogota"),
    ("¿Qué animal es capaz de imitar la voz humana?", "loro"),
    ("¿Qué deporte se juega con 11 jugadores por equipo?", "futbol"),
    ("¿Qué país inventó el chocolate?", "mexico"),
    ("¿Cuál es la capital de Chile?", "santiago"),
    ("¿Quién creó Microsoft?", "bill gates"),
    ("¿Quién creó Apple?", "steve jobs"),
    ("¿Cuántos bits tiene un byte?", "8"),
    ("¿Cuál es la capital de Uruguay?", "montevideo"),
    ("¿Qué planeta es conocido como el gigante gaseoso?", "jupiter"),

    ("¿Quién pintó La Noche Estrellada?", "van gogh"),
    ("¿Qué país tiene el desierto del Sahara?", "africa"),
    ("¿Qué animal es el más grande del mundo?", "ballena azul"),
    ("¿Cuál es la capital de Corea del Sur?", "seul"),
    ("¿Qué país inventó el ajedrez?", "india"),
    ("¿Quién descubrió la penicilina?", "fleming"),
    ("¿Cuál es el país con más volcanes?", "indonesia"),
    ("¿Cuál es el país con más islas?", "suecia"),
    ("¿Qué capa de la Tierra pisamos?", "corteza"),
    ("¿Qué animal es famoso por su lentitud?", "perezoso")
]


# -----------------------------------------
# Enviar mensaje a TODOS
# -----------------------------------------
def broadcast(msg):
    for conn in clientes:
        try:
            conn.send(msg.encode())
        except:
            pass

# -----------------------------------------
# Hilo de cada cliente
# -----------------------------------------
def manejar_cliente(conn):
    nombre = conn.recv(1024).decode().strip()
    clientes[conn] = nombre
    puntajes[nombre] = 0

    print(f"🟢 {nombre} se unió al juego.")
    broadcast(f"🟢 {nombre} se unió al juego.")

    # Mantener vivo sin expulsar
    while True:
        try:
            time.sleep(1)
        except:
            break

    print(f"🔴 {nombre} se desconectó.")
    broadcast(f"🔴 {nombre} salió del juego.")
    del clientes[conn]
    conn.close()


# -----------------------------------------
# Juego de TRIVIA
# -----------------------------------------
def juego_trivia():
    time.sleep(3)
    broadcast("\n🎮 ¡Comienza la TRIVIA! 🎮\n")

    for pregunta, correcta in preguntas:
        broadcast(f"\n❓ Pregunta: {pregunta}")
        broadcast("⏳ Tienen 10 segundos para responder...\n")

        respuestas = {}

        # Recibir respuestas durante 10 segundos
        inicio = time.time()
        while time.time() - inicio < 10:
            for conn in list(clientes.keys()):
                try:
                    conn.settimeout(0.1)
                    data = conn.recv(1024).decode().strip().lower()
                    if data:
                        respuestas[clientes[conn]] = data
                except:
                    pass

        # Evaluar respuestas
        broadcast("⏱ ¡Tiempo!")
        for jugador, resp in respuestas.items():
            if resp == correcta.lower():
                puntajes[jugador] += 1
                broadcast(f"✔ {jugador} respondió BIEN (+1 punto)")
            else:
                broadcast(f"✖ {jugador} respondió mal")

        # Mostrar tabla de puntajes
        tabla = "\n🏆 PUNTAJES ACTUALES:\n"
        for p, s in puntajes.items():
            tabla += f" - {p}: {s} puntos\n"

        broadcast(tabla)
        time.sleep(3)

    # Fin del juego
    broadcast("\n🎉 FIN DEL JUEGO 🎉")
    ganador = max(puntajes, key=puntajes.get)
    broadcast(f"🥇 GANADOR: {ganador} con {puntajes[ganador]} puntos\n")


# -----------------------------------------
# Servidor principal
# -----------------------------------------
def main():
    host = "127.0.0.1"
    port = 6000

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen()

    print(f"🟢 Servidor de TRIVIA iniciado en {host}:{port}")

    threading.Thread(target=juego_trivia, daemon=True).start()

    while True:
        conn, addr = server.accept()
        hilo = threading.Thread(target=manejar_cliente, args=(conn,))
        hilo.start()

if __name__ == "__main__":
    main()
