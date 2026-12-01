import tkinter as tk
from tkinter import ttk
import math

def formatear(x):
    # Deja el numero si es entero, sin decimales.
    # Si no, con maximo 4 decimales y sin ceros de mas.
    if abs(x - round(x)) < 0.0000001:
        return str(int(round(x)))
    return f"{x:.4f}".rstrip("0").rstrip(".")

def evaluar(a, b, c, x):
    # Calcula el valor de ax^2 + bx + c para un x dado.
    # Se usa para probar el signo en cada intervalo.
    return a * x * x + b * x + c

def texto_coeficiente(valor, letra, primero=False):
    # Escribe un termino como " - 5x" o " + 6", con su signo.
    # Sirve para armar la ecuacion como se ve en clase.
    if valor == 0:
        return ""
    signo = " + " if valor > 0 else " - "
    if primero:
        signo = "" if valor > 0 else "-"
    numero = "" if abs(valor) == 1 and letra else formatear(abs(valor))
    return f"{signo}{numero}{letra}"

def armar_ecuacion(a, b, c, simbolo):
    # Arma el texto de la ecuacion, por ejemplo: x^2 - 5x + 6 > 0
    izquierda = texto_coeficiente(a, "x²", primero=True)
    izquierda += texto_coeficiente(b, "x")
    izquierda += texto_coeficiente(c, "")
    if izquierda == "":
        izquierda = "0"
    return f"{izquierda} {simbolo} 0"

def calcular_pasos(a, b, c, modo, simbolo):
    # Aqui esta todo el procedimiento paso a paso.
    # Recibe los numeros y devuelve el texto completo
    # que se muestra en la pantalla. No toca la ventana,
    # por eso se puede probar y entender por partes.
    lineas = []

    # Vamos escribir la ecuacion o desigualdad que se va a resolver
    lineas.append("PASO 1: La ecuacion a resolver")
    lineas.append(f"  {armar_ecuacion(a, b, c, simbolo)}")
    lineas.append(f"  a = {formatear(a)},  b = {formatear(b)},  c = {formatear(c)}")
    lineas.append("")

    # Ayuda a calcular el discriminante
    # Formula: Δ = b^2 - 4ac
    discriminante = b * b - 4 * a * c
    lineas.append("PASO 2: Discriminante")
    lineas.append(f"  Δ = b² - 4ac = ({formatear(b)})² - 4({formatear(a)})({formatear(c)})")
    lineas.append(f"  Δ = {formatear(discriminante)}")
    lineas.append("")

    # Paso 3: decir que tipo de soluciones hay segun el discriminante
    # Δ > 0: dos raices reales distintas
    # Δ = 0: una raiz doble
    # Δ < 0: sin soluciones reales (raices complejas)
    lineas.append("PASO 3: Tipo de soluciones segun Δ")
    if discriminante > 0:
        lineas.append("  Δ > 0  →  dos raices reales distintas.")
    elif discriminante == 0:
        lineas.append("  Δ = 0  →  una raiz doble (las dos raices son iguales).")
    else:
        lineas.append("  Δ < 0  →  sin soluciones reales (las raices son complejas).")
    lineas.append("")

    # Sirve para calcular las raices con la formula general
    # Formula: x = (-b ± √Δ) / 2a
    raices = []
    if discriminante > 0:
        raiz_delta = math.sqrt(discriminante)
        x1 = (-b - raiz_delta) / (2 * a)
        x2 = (-b + raiz_delta) / (2 * a)
        raices = sorted([x1, x2])
        lineas.append("PASO 4: Raices (formula general)")
        lineas.append("  x = (-b ± √Δ) / 2a")
        lineas.append(f"  x1 = ({formatear(-b)} - √{formatear(discriminante)}) / {formatear(2 * a)} = {formatear(raices[0])}")
        lineas.append(f"  x2 = ({formatear(-b)} + √{formatear(discriminante)}) / {formatear(2 * a)} = {formatear(raices[1])}")
    elif discriminante == 0:
        x1 = -b / (2 * a)
        raices = [x1]
        lineas.append("PASO 4: Raiz doble (formula general)")
        lineas.append("  x = -b / 2a")
        lineas.append(f"  x = {formatear(-b)} / {formatear(2 * a)} = {formatear(x1)}")
    else:
        # Si no hay raices se muestran las complejas, parte real y la imaginaria
        parte_real = -b / (2 * a)
        parte_imag = math.sqrt(-discriminante) / (2 * a)
        lineas.append("PASO 4: Raices complejas (formula general)")
        lineas.append(f"  x = {formatear(parte_real)} ± {formatear(parte_imag)}i")
    lineas.append("")

    # Sirve para entender hacia donde abre la parabola
    # xv = -b / 2a  y  yv se calcula evaluando la funcion en xv
    xv = -b / (2 * a)
    yv = evaluar(a, b, c, xv)
    abre = "hacia arriba" if a > 0 else "hacia abajo"
    lineas.append("PASO 5: Vertice (para el analisis de signos)")
    lineas.append(f"  xv = -b / 2a = {formatear(xv)}")
    lineas.append(f"  yv = f({formatear(xv)}) = {formatear(yv)}")
    lineas.append(f"  Vertice: ({formatear(xv)}, {formatear(yv)}), la parabola abre {abre}.")
    lineas.append("")

    # Si es ecuacion la solucion son las raices
    if modo == "ecuacion":
        lineas.append("SOLUCION")
        if discriminante > 0:
            lineas.append(f"  x1 = {formatear(raices[0])},  x2 = {formatear(raices[1])}")
        elif discriminante == 0:
            lineas.append(f"  x = {formatear(raices[0])}  (raiz doble)")
        else:
            lineas.append("  Sin soluciones reales.")
        return "\n".join(lineas)

    # Aqui hacemos un analisis de signos por intervalos 
    # Se parte la recta en intervalos usando las raices como
    # puntos criticos, se prueba un numero de cada intervalo
    # y se anota si la funcion sale positiva o negativa
    # si a es negativa, los signos salen al reves que con a positiva.
    lineas.append("PASO 6: Analisis de signos por intervalos")
    if discriminante > 0:
        r1, r2 = raices
        intervalos = [
            (f"(-∞, {formatear(r1)})", r1 - 1),
            (f"({formatear(r1)}, {formatear(r2)})", (r1 + r2) / 2),
            (f"({formatear(r2)}, ∞)", r2 + 1),
        ]
    elif discriminante == 0:
        r1 = raices[0]
        intervalos = [
            (f"(-∞, {formatear(r1)})", r1 - 1),
            (f"({formatear(r1)}, ∞)", r1 + 1),
        ]
    else:
        # Si no hay el signo es el mismo en toda la recta, el de A
        intervalos = [("(-∞, ∞)", 0)]

    # Se guarda el signo de cada intervalo siguiente
    signos = []
    for nombre, prueba in intervalos:
        valor = evaluar(a, b, c, prueba)
        signo = "+" if valor > 0 else ("-" if valor < 0 else "0")
        signos.append(signo)
        lineas.append(f"  En {nombre}: pruebo x = {formatear(prueba)}, "
                      f"f(x) = {formatear(valor)}  →  signo {signo}")
    lineas.append("")

    # Elegimos los intervalos que cumplen la desigualdad
    # > 0: me quedo con los intervalos con signo +
    # < 0: me quedo con los intervalos con signo -
    # >= 0 y <= 0: igual, pero incluyendo las raices (los puntos criticos)
    lineas.append("PASO 7: Solucion de la desigualdad")
    incluye_raiz = simbolo in (">=", "<=")
    # Que signo busco segun el simbolo de la desigualdad
    busca_positivo = simbolo in (">", ">=")

    if discriminante < 0:
        # Sin raices: o se cumple en todos los reales o en ninguno
        signo_unico = "+" if a > 0 else "-"
        cumple = (busca_positivo and signo_unico == "+") or (not busca_positivo and signo_unico == "-")
        if cumple:
            lineas.append("  Como el signo es el mismo en toda la recta y si cumple,")
            lineas.append("  Solucion: todos los reales, (-∞, ∞).")
        else:
            lineas.append("  Como el signo es el mismo en toda la recta y no cumple,")
            lineas.append("  Solucion: sin solucion.")
        return "\n".join(lineas)

    if discriminante == 0:
        r1 = raices[0]
        signo_intervalos = "+" if a > 0 else "-"
        cumple_intervalos = (busca_positivo and signo_intervalos == "+") or (not busca_positivo and signo_intervalos == "-")
        if cumple_intervalos:
            if incluye_raiz:
                lineas.append("  Solucion: todos los reales, (-∞, ∞).")
            else:
                lineas.append(f"  Solucion: (-∞, {formatear(r1)}) ∪ ({formatear(r1)}, ∞).")
        else:
            if incluye_raiz:
                lineas.append(f"  Solucion: x = {formatear(r1)}  (solo la raiz).")
            else:
                lineas.append("  Solucion: sin solucion.")
        return "\n".join(lineas)

    # Caso con dos raices distintas: se arma la union de intervalos
    r1, r2 = raices
    partes = []
    for (nombre, _prueba), signo in zip(intervalos, signos):
        cumple = (busca_positivo and signo == "+") or (not busca_positivo and signo == "-")
        if cumple:
            partes.append(nombre)
    if not partes:
        lineas.append("  Ningun intervalo cumple la desigualdad.")
        lineas.append("  Solucion: sin solucion.")
    else:
        # Si el simbolo incluye el igual (>= o <=), las raices entran
        # en la solucion, asi que los intervalos se cierran con [ ]
        if incluye_raiz:
            partes_cerradas = []
            for parte in partes:
                parte = parte.replace("(-∞", "(-∞").replace(", ∞)", ", ∞)")
                partes_cerradas.append(parte)
            # Se cierran los extremos que son raices, no el infinito
            solucion = " ∪ ".join(partes_cerradas)
            solucion = solucion.replace(f"(-∞, {formatear(r1)})", f"(-∞, {formatear(r1)}]")
            solucion = solucion.replace(f"({formatear(r1)}, {formatear(r2)})", f"[{formatear(r1)}, {formatear(r2)}]")
            solucion = solucion.replace(f"({formatear(r2)}, ∞)", f"[{formatear(r2)}, ∞)")
            lineas.append(f"  Solucion: {solucion}.")
        else:
            lineas.append(f"  Solucion: {' ∪ '.join(partes)}.")
    return "\n".join(lineas)

# --- Ventana principal ---

window = tk.Tk()  # Crea la ventana principal
window.title("Calculadora de Ecuaciones Cuadraticas y Desigualdades")
window.resizable(False, False)  # Que no se pueda cambiar el tamaño

# --- Menu para elegir entre ecuacion o desigualdad ---
modo_var = tk.StringVar(value="ecuacion")  # Guarda la opcion elegida
simbolo_var = tk.StringVar(value=">")  # Guarda el simbolo de la desigualdad

# Marco de arriba: titulo y menu
frame_menu = tk.Frame(window)
frame_menu.grid(row=0, column=0, columnspan=4, padx=5, pady=5, sticky="w")

tk.Label(frame_menu, text="¿Que quieres resolver?",
         font=("Arial", 11, "bold")).pack(anchor="w")
tk.Radiobutton(frame_menu, text="Ecuacion  (= 0)", variable=modo_var,
               value="ecuacion", font=("Arial", 11)).pack(anchor="w")
tk.Radiobutton(frame_menu, text="Desigualdad", variable=modo_var,
               value="desigualdad", font=("Arial", 11)).pack(anchor="w")
tk.Radiobutton(frame_menu, text="Operacion basica", variable=modo_var,
               value="basica", font=("Arial", 11)).pack(anchor="w")

# Menu desplegable con el tipo de desigualdad: >, <, >=, <=
frame_signo = tk.Frame(window)
frame_signo.grid(row=1, column=0, columnspan=4, padx=5, pady=2, sticky="w")
tk.Label(frame_signo, text="Tipo de desigualdad:", font=("Arial", 11)).pack(side="left")
menu_signo = ttk.OptionMenu(frame_signo, simbolo_var, ">", ">", "<", ">=", "<=")
menu_signo.pack(side="left", padx=5)

# --- Entradas para los coeficientes a, b y c ---
frame_datos = tk.Frame(window)
frame_datos.grid(row=2, column=0, columnspan=4, padx=5, pady=5)

tk.Label(frame_datos, text="a =", font=("Arial", 14)).grid(row=0, column=0, padx=2)
entry_a = tk.Entry(frame_datos, font=("Arial", 14), width=6, justify="right")
entry_a.grid(row=0, column=1, padx=2)

tk.Label(frame_datos, text="b =", font=("Arial", 14)).grid(row=0, column=2, padx=2)
entry_b = tk.Entry(frame_datos, font=("Arial", 14), width=6, justify="right")
entry_b.grid(row=0, column=3, padx=2)

tk.Label(frame_datos, text="c =", font=("Arial", 14)).grid(row=0, column=4, padx=2)
entry_c = tk.Entry(frame_datos, font=("Arial", 14), width=6, justify="right")
entry_c.grid(row=0, column=5, padx=2)

# Es una pantalla grande en lugar de un solo Entry,
# porque el procedimiento no cabe en una sola linea
display = tk.Text(window, font=("Arial", 11), width=58, height=18,
                  wrap="word", bd=5, relief=tk.RIDGE)
display.grid(row=3, column=0, columnspan=4, padx=5, pady=5, sticky="nsew")
display.insert("1.0", "Escribe a, b y c, elige ecuacion o desigualdad y presiona =")
display.config(state="disabled")  # Que no se pueda editar a mano

def mostrar_texto(texto):
    # Borra la pantalla y escribe el texto nuevo ahi mismo
    display.config(state="normal")
    display.delete("1.0", tk.END)
    display.insert("1.0", texto)
    display.config(state="disabled")

def leer_numero(texto):
    # Convierte lo escrito en un numero.
    # Acepta coma decimal (1,5) y punto (1.5).
    # Si son letras, lanza error para avisar con un mensaje claro.
    texto = texto.strip().replace(",", ".")
    return float(texto)

def press(key):
    # Agrega lo presionado a la pantalla.
    # Aqui se deja para no perder la base, aunque el calculo
    # principal se hace con el boton = (funcion equal).
    display.config(state="normal")
    display.insert(tk.END, str(key))
    display.config(state="disabled")

def clear():
    # Boton C, borra todo y deja las
    # entradas de a, b y c vacias para empezar de nuevo.
    # Tambien borra los dos numeros de las operaciones basicas.
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    entry_c.delete(0, tk.END)
    entry_num1.delete(0, tk.END)
    entry_num2.delete(0, tk.END)
    mostrar_texto("Elige que quieres resolver: ecuacion, desigualdad u operacion basica.")

def equal():
    # Primero valida los datos y despues muestra
    # el procedimiento paso a paso en la pantalla.
    # Si elegiste Operacion basica, el boton = no se usa:
    # ahi se usan los botones +, -, * y / de abajo
    if modo_var.get() == "basica":
        mostrar_texto("Elegiste Operacion basica.\n"
                      "Escribe los dos numeros abajo y presiona +, -, * o /.")
        return

    try:
        # Validacion: que a, b y c sean numeros, no letras
        a = leer_numero(entry_a.get())
        b = leer_numero(entry_b.get())
        c = leer_numero(entry_c.get())
    except ValueError:
        mostrar_texto("Error: escribe solo numeros en a, b y c.\n"
                      "Por ejemplo: a = 1, b = -5, c = 6")
        return

    # Validacion: a no puede ser 0, si no, no es cuadratica
    if a == 0:
        mostrar_texto("Error: a no puede ser 0.\n"
                      "Si a = 0 ya no es una ecuacion cuadratica.")
        return

    # Segun el menu, se resuelve ecuacion (= 0) o desigualdad
    modo = modo_var.get()
    simbolo = "=" if modo == "ecuacion" else simbolo_var.get()
    resultado = calcular_pasos(a, b, c, modo, simbolo)
    mostrar_texto(resultado)

def operacion_basica(op):
    # Operaciones basicas: suma, resta, multiplicacion y division.
    # Lee los dos numeros de las casillas nuevas, abajo.
    # Usa leer_numero y formatear, que ya existen arriba.
    try:
        n1 = leer_numero(entry_num1.get())
        n2 = leer_numero(entry_num2.get())
    except ValueError:
        mostrar_texto("Error: escribe solo numeros en las operaciones basicas.")
        return

    # Hace la operacion segun el boton que se presiono
    if op == "+":
        resultado = n1 + n2
    elif op == "-":
        resultado = n1 - n2
    elif op == "*":
        resultado = n1 * n2
    elif op == "/":
        # No se puede dividir entre cero
        if n2 == 0:
            mostrar_texto("Error: no se puede dividir entre cero.")
            return
        resultado = n1 / n2

    # Muestra el resultado en la misma pantalla
    mostrar_texto(f"Operacion basica\n  {formatear(n1)} {op} {formatear(n2)} = {formatear(resultado)}")

# --- Operaciones basicas  ---
# Dos casillas para los numeros y un boton por operacion.
# Va en la fila 4, arriba de C y =, asi primero eliges
# si haces una operacion basica o una cuadratica.
frame_basicas = tk.Frame(window)
frame_basicas.grid(row=4, column=0, columnspan=4, padx=5, pady=5)

tk.Label(frame_basicas, text="Operaciones basicas:", font=("Arial", 11, "bold")).grid(row=0, column=0, columnspan=6, sticky="w")

entry_num1 = tk.Entry(frame_basicas, font=("Arial", 14), width=6, justify="right")
entry_num1.grid(row=1, column=0, padx=2)

entry_num2 = tk.Entry(frame_basicas, font=("Arial", 14), width=6, justify="right")
entry_num2.grid(row=1, column=1, padx=2)

# Un boton por operacion, con lambda para pasarle el simbolo
botones_basicos = []
for i, op in enumerate(["+", "-", "*", "/"]):
    boton = tk.Button(frame_basicas, text=op, font=("Arial", 16, "bold"),
                      width=3, height=1,
                      command=lambda o=op: operacion_basica(o))
    boton.grid(row=1, column=2 + i, padx=2)
    botones_basicos.append(boton)

# --- Botones de la calculadora---
# Ahora quedan abajo, en la fila 5: C para limpiar y = para calcular
# las cuadraticas, porque los numeros se escriben directo en a, b y c
boton_limpiar = tk.Button(window, text="C", font=("Arial", 16, "bold"),
                          width=5, height=2, command=clear)
boton_limpiar.grid(row=5, column=0, columnspan=2, padx=2, pady=2, sticky="nsew")

boton_igual = tk.Button(window, text="=", font=("Arial", 16, "bold"),
                        width=5, height=2, command=equal)
boton_igual.grid(row=5, column=2, columnspan=2, padx=2, pady=2, sticky="nsew")


def actualizar_modo(*args):
    # Esta funcion se corre cada vez que cambias de opcion en el menu de arriba. 
    #Apaga lo que no se usa y prendelo que si, para que no se mezclen las dos calculadoras.
    # Si elegiste Operacion basica: se apagan a, b, c y eltipo de desigualdad
    # y se prenden los dos numeros y los botones +, -, * y /.
    # Si elegiste Ecuacion o Desigualdad: es al reves.
    basica = modo_var.get() == "basica"
    estado_cuad = "disabled" if basica else "normal"
    estado_bas = "normal" if basica else "disabled"
    entry_a.config(state=estado_cuad)
    entry_b.config(state=estado_cuad)
    entry_c.config(state=estado_cuad)
    menu_signo.config(state=estado_cuad)
    entry_num1.config(state=estado_bas)
    entry_num2.config(state=estado_bas)
    for boton in botones_basicos:
        boton.config(state=estado_bas)
    boton_igual.config(state="disabled" if basica else "normal")

# Cada vez que cambia el menu, se corre actualizar_modo
modo_var.trace_add("write", actualizar_modo)
actualizar_modo()  # Que empiece bien desde que abre la ventana

# --- Mantener la ventana abierta ---
if __name__ == "__main__":
    window.mainloop()