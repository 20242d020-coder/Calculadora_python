import tkinter as tk
from tkinter import messagebox

# Configuración de la ventana principal
ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("350x450")
ventana.configure(bg="#2c3e50")

# Variable para almacenar la operación
expresion = ""

def presionar_boton(item):
    global expresion
    expresion = expresion + str(item)
    entrada_texto.set(expresion)

def limpiar_pantalla():
    global expresion
    expresion = ""
    entrada_texto.set("")

def calcular_resultado():
    global expresion
    try:
        # Evalúa la cadena matemática de forma segura
        resultado = str(eval(expresion))
        entrada_texto.set(resultado)
        expresion = resultado  # Permite seguir operando con el resultado
    except ZeroDivisionError:
        messagebox.showerror("Error", "No se puede dividir entre cero.")
        limpiar_pantalla()
    except Exception:
        messagebox.showerror("Error", "Operación inválida.")
        limpiar_pantalla()

# Variable de control de texto para la pantalla
entrada_texto = tk.StringVar()

# Cuadro de texto / Pantalla de la calculadora
pantalla = tk.Entry(
    ventana, 
    textvariable=entrada_texto, 
    font=('Arial', 24, 'bold'), 
    bd=10, 
    insertwidth=4, 
    width=14, 
    borderwidth=0, 
    justify='right',
    bg="#ecf0f1",
    fg="#2c3e50"
)
pantalla.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

# Diseño de los botones (Texto, Fila, Columna)
botones = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# Estilo para los botones
estilo_botones = {
    "font": ('Arial', 14, 'bold'),
    "fg": "#ffffff",
    "bg": "#34495e",
    "activebackground": "#415b76",
    "activeforeground": "#ffffff",
    "borderwidth": 0,
    "width": 5,
    "height": 2
}

# Creación e inserción de botones en la ventana
for (texto, fila, columna) in botones:
    if texto == '=':
        btn = tk.Button(ventana, text=texto, command=calcular_resultado, **estilo_botones)
        btn.configure(bg="#2ecc71", activebackground="#27ae60") # Botón verde
    elif texto == 'C':
        btn = tk.Button(ventana, text=texto, command=limpiar_pantalla, **estilo_botones)
        btn.configure(bg="#e74c3c", activebackground="#c0392b") # Botón rojo
    elif texto in ['/', '*', '-', '+']:
        btn = tk.Button(ventana, text=texto, command=lambda t=texto: presionar_boton(t), **estilo_botones)
        btn.configure(bg="#3498db", activebackground="#2980b9") # Botones azules de operación
    else:
        btn = tk.Button(ventana, text=texto, command=lambda t=texto: presionar_boton(t), **estilo_botones)
    
    btn.grid(row=fila, column=columna, padx=5, pady=5)

# Iniciar el bucle de la aplicación gráfica
ventana.mainloop()
