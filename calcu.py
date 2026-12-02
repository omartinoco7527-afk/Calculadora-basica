#definimos las funciones de las operaciones:

def calcular():
    expresion = caja_texto.get()

    # 1. Traducir símbolos visuales a operadores reales de Python
    expresion = expresion.replace("x", "*")
    expresion = expresion.replace("÷", "/")
    expresion = expresion.replace("%", "/100")

    try:
    # Obtiene todo el texto de la caja (ej. "8+5") y lo resuelve
        resultado = eval(expresion)

    # reemplaza al resultado
        caja_texto.delete(0, "end")
        caja_texto.insert(0, str(resultado))
    except:
    #para que no me lo rompan
        caja_texto.delete(0, "end")
        caja_texto.insert(0, "Error")

def borrar():
    caja_texto.delete(0, "end")

def borrar_uno():
    texto_actual = caja_texto.get()
    longitud = len(texto_actual)
    if longitud > 0:
        caja_texto.delete(longitud - 1, "end")


def crear_botones(ventana, caja_texto):
    # (texto, fila, columna, función_especial, color de botonrd y lod colores de texto)
    botones = [
        ("C", 1, 0, borrar,"#242424", "#FF6A00"),
        ("⌫", 1, 1, borrar_uno,"#242424","#FF6A00"),
        ("7", 2, 0, None,"#242424", "#FFFFFF"),
        ("8", 2, 1, None,"#242424","#FFFFFF"),
        ("9", 2, 2, None,"#242424","#FFFFFF"),
        ("4", 3, 0, None,"#242424","#FFFFFF"),
        ("5", 3, 1, None,"#242424","#FFFFFF"),
        ("6", 3, 2, None,"#242424","#FFFFFF"),
        ("1", 4, 0, None,"#242424","#FFFFFF"),
        ("2", 4, 1, None,"#242424","#FFFFFF"),
        ("3", 4, 2, None,"#242424","#FFFFFF"),
        ("0", 5, 1, None,"#242424","#FFFFFF"),
        (".", 5, 2, None,"#242424","#FFFFFF"),
        ("%", 1, 2, None,"#242424","#FF6A00"),
        ("÷", 1, 3, None,"#242424","#FF6A00"),
        ("x", 2, 3, None,"#242424","#FF6A00"),
        ("-", 3, 3, None,"#242424","#FF6A00"),
        ("+", 4, 3, None,"#242424","#FF6A00"),
        ("=", 5, 3, calcular,"#FF6A00","#FFFFFF"),
        ("❌", 5, 0, ventana.destroy, "#FF0000", "#FFFFFF")
        ]


#se genera un bucle para llamar cada botón con su configuración (si es que la tiene)  
    for texto, fila, col, accion, color, color_texto in botones:
        comando = accion if accion else lambda t=texto: caja_texto.insert("end", t)
        boton = tk.Button(ventana, text=texto, command=comando, bg=color, fg=color_texto,  font=("Arial", 14, "bold"))
        boton.grid(row=fila, column=col,sticky="nsew", padx=2, pady=2,)

#importamos tk y la configuracion de la ventana

import tkinter as tk 
ventana = tk.Tk()
ventana.title("Calculadora Básica")
ventana.geometry("350x400")
ventana.configure(background= "#000000")
ventana.resizable(0, 0)

# Peso de columnas y filas 
for col in range(4):
    ventana.columnconfigure(col, weight=1)

for fila in range(0, 6):
    ventana.rowconfigure(fila, weight=1)

caja_texto = tk.Entry(ventana, font=("Arial", 24),justify="right")
caja_texto.grid(row=0, column=0, columnspan=4,sticky="nsew",padx=5, pady=10)
caja_texto.configure(background= "#FFFFFF")
caja_texto.configure(fg="#000000")



# Llamamar a la función :v
crear_botones(ventana, caja_texto)


ventana.mainloop()



