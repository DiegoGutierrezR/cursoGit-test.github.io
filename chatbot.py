import tkinter as tk
from tkinter import messagebox
import random
import datetime
import time

"MI Chatbot Bancario"
# DATOS DE LA CUENTA
cuenta = "12 34567890123456 9"
saldoActual = 1600.00

saldosAnteriores = {
    "1": str(round(saldoActual * random.random(), 2)),
    "2": str(round(saldoActual * random.random(), 2)),
    "3": str(round(saldoActual * random.random(), 2))
}


# FUNCIONES DEL MENÚ, RESPUESTAS

def procesar_menu(texto):
    texto = texto.lower()

    
    # CONSULTAS BANCARIAS
    
    if "cuenta" in texto:
        return f"Tu cuenta CLABE es: {cuenta}"

    elif "saldo actual" in texto:
        return f"Tu saldo actual es: ${saldoActual} pesos"

    elif "mensual" in texto or "mes" in texto:
        saldo = round(saldoActual * random.random(), 2)
        return f"Saldo mensual estimado ({time.ctime()}): {saldo} pesos"

    elif "3 meses" in texto or "tres meses" in texto or "ultimos" in texto:
        fecha_actual = datetime.date.today()
        respuesta = f"Fecha actual: {fecha_actual}\nSaldo: {round(saldoActual * random.random(), 2)} pesos\n\n"

        for i in range(1, 4):
            fecha_ant = fecha_actual - datetime.timedelta(days=i * 28)
            respuesta += f"Mes {i} atrás: {fecha_ant} — {saldosAnteriores[str(i)]} pesos\n"

        return respuesta

    
    # INTERACCIONES SENCILLAS
    
    elif "hora" in texto:
        return f"La hora actual es: {datetime.datetime.now().strftime('%H:%M:%S')}"

    elif "fecha" in texto:
        return f"Hoy es: {datetime.date.today()}"

    elif "saludo" in texto:
        return "¡Hola! Espero que estés teniendo un buen día 🙂"

    elif "random" in texto:
        return f"Tu número aleatorio es: {random.randint(1, 100)}"

    elif "tip" in texto:
        tips = [
            "Ahorrar el 10% de tu ingreso te dará estabilidad.",
            "No gastes más de lo que ganas.",
            "Lleva un control simple de tus gastos diarios.",
            "Evita compras impulsivas, espera 48 horas.",
            "Revisa tu saldo cada semana."
        ]
        return random.choice(tips)

    elif "ayuda" in texto:
        return (
            "Puedo ayudarte con estas peticiones:\n"
            "- gracias\n"
            "- cuenta\n"
            "- saldo actual\n"
            "- balance mensual\n"
            "- últimos 3 meses\n"
            "- hora\n"
            "- fecha\n"
            "- saludo\n"
            "- random\n"
            "- tip\n"
            "- salir"
        )

    elif "salir" in texto:
        return "__cerrar_menu__"

    else:
        return ("No entendí tu petición.\n"
                "Escribe 'ayuda' para ver todas las opciones.")



# VENTANA DEL MENÚ 
def abrir_menu_gui():

    # Crea la ventana emergente
    ventana_menu = tk.Toplevel()
    ventana_menu.title("Menú Bancario (por texto)")
    ventana_menu.geometry("420x450")

    tk.Label(ventana_menu, text="MENÚ BANCARIO", font=("Arial", 15, "bold")).pack(pady=5)

    chat_menu = tk.Text(ventana_menu, width=50, height=20)
    chat_menu.pack(pady=10)

    entrada_menu = tk.Entry(ventana_menu, width=40, font=("Arial", 12))
    entrada_menu.pack(side="left", padx=10)

    # Envia el mensaje al menú
    def enviar_menu():
        texto = entrada_menu.get()
        chat_menu.insert(tk.END, f"Tú: {texto}\n")
        entrada_menu.delete(0, tk.END)

        respuesta = procesar_menu(texto)

        if respuesta == "__cerrar_menu__":
            ventana_menu.destroy()
            return

        chat_menu.insert(tk.END, f"Sistema: {respuesta}\n\n")

    boton_enviar = tk.Button(ventana_menu, text="Enviar", command=enviar_menu)
    boton_enviar.pack(side="left")

    # Mensaje inicial
    chat_menu.insert(tk.END,
        "Bienvenido al menú bancario.\n"
        "Escribe una petición como:\n"
        "- cuenta\n"
        "- balance mensual\n"
        "- últimos 3 meses\n"
        "- salir (para cerrar)\n\n"
    )


# CHATBOT PRINCIPAL
respuestas = {
    "hola": ["Hola, ¿cómo estás?", "Hola, ¿en qué puedo ayudarte?"],
    "adios": ["Adiós, que tengas un buen día", "Hasta luego"],
    "ayuda": ["Puedes escribirme 'menu' para ver operaciones bancarias."]

}

palabras_menu = ["menu", "cuenta", "saldo", "operaciones", "banco","consulta"]

def procesar_mensaje():
    texto = entrada.get().lower()

    chat.insert(tk.END, f"Tú: {texto}\n")
    entrada.delete(0, tk.END)

    # Abre el menú si el nosotros lo pedimos
    for palabra in palabras_menu:
        if palabra in texto:
            chat.insert(tk.END, "Chatbot: Abriendo menú bancario...\n\n")
            abrir_menu_gui()
            return

    # Respuestas normales del chatbot
    for clave in respuestas:
        if clave in texto:
            respuesta = random.choice(respuestas[clave])
            chat.insert(tk.END, f"Chatbot: {respuesta}\n\n")
            return

    chat.insert(tk.END, "Chatbot: No entendí, intenta otra vez.\n\n")


# INTERFAZ PRINCIPAL
ventana = tk.Tk()
ventana.title("Chatbot Bancario")
ventana.geometry("410x500")

tk.Label(ventana, text="Chatbot Bancario", font=("Arial", 16, "bold")).pack(pady=5)

chat = tk.Text(ventana, width=48, height=20)
chat.pack(pady=10)

entrada = tk.Entry(ventana, width=35, font=("Arial", 12))
entrada.pack(side="left", padx=10)

tk.Button(ventana, text="Enviar", command=procesar_mensaje).pack(side="left")

ventana.mainloop()
