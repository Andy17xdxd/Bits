import tkinter as tk
import random
import time
import threading

# ---------------- FUNCIONES ---------------- #

def generar_bits():
    return ''.join(str(random.randint(0, 1)) for _ in range(16))

def iniciar_simulacion():
    canvas.delete("all")

    entrada = entrada_var.get()
    salida = salida_var.get()
    bits = generar_bits()

    # Dibujar interfaces
    canvas.create_rectangle(20, 80, 200, 140, fill="#ADD8E6")
    canvas.create_text(110, 110, text=entrada, font=("Arial", 12, "bold"))

    canvas.create_rectangle(600, 80, 780, 140, fill="#90EE90")
    canvas.create_text(690, 110, text=salida, font=("Arial", 12, "bold"))

    # Animar bits
    x = 220
    y = 110

    for bit in bits:
        bit_text = canvas.create_text(x, y, text=bit, font=("Consolas", 14, "bold"))
        canvas.update()
        time.sleep(0.2)
        x += 22

def ejecutar():
    hilo = threading.Thread(target=iniciar_simulacion)
    hilo.start()

# ---------------- INTERFAZ ---------------- #

ventana = tk.Tk()
ventana.title("Simulación de Flujo de Bits")
ventana.geometry("820x300")
ventana.resizable(False, False)

entrada_var = tk.StringVar(value="HDMI")
salida_var = tk.StringVar(value="Serial")

frame = tk.Frame(ventana)
frame.pack(pady=10)

tk.Label(frame, text="Entrada:").grid(row=0, column=0, padx=5)
tk.OptionMenu(frame, entrada_var, "HDMI", "USB").grid(row=0, column=1)

tk.Label(frame, text="Salida:").grid(row=0, column=2, padx=5)
tk.OptionMenu(frame, salida_var, "HDMI", "Serial").grid(row=0, column=3)

tk.Button(frame, text="Iniciar Simulación", command=ejecutar).grid(row=0, column=4, padx=10)

canvas = tk.Canvas(ventana, width=800, height=180, bg="white")
canvas.pack()

ventana.mainloop()