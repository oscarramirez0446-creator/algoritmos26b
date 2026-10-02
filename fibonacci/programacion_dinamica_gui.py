"""
Programa educativo de Programación Dinámica con interfaz gráfica en Tkinter.

Incluye cuatro herramientas principales:
  1. Fila de monedas: resuelve el problema de seleccionar monedas no adyacentes
     para maximizar el valor total.
  2. Generador de cambio: encuentra la mínima cantidad de monedas necesarias
     para formar una suma exacta usando ciertas denominaciones.
  3. Fibonacci con P. Dinámica: compara memoización, tabulación y optimización
     de espacio para calcular Fibonacci.
  4. Comparativa: sin P.D. vs con P.D.: muestra la diferencia de tiempo,
     llamadas recursivas y memoria entre una solución recursiva ingenua y otra
     con programación dinámica.

Estructura general:
- Las funciones matemáticas implementan los algoritmos.
- Las clases que comienzan con "Ventana" crean ventanas GUI con entradas,
  botones y salidas de texto/gráficas.
- El menú principal permite abrir cada herramienta desde una interfaz común.

Cómo se usa:
- Se ejecuta con python programacion_dinamica_gui.py.
- Cada ventana tiene campos de entrada separados por comas.
- El botón "Usar valores predeterminados" carga un ejemplo.
- El botón "Calcular" ejecuta el algoritmo con los datos ingresados.
- El botón "Limpiar" borra los valores e información mostrada.
"""
import queue
import sys
import threading
import time
import tracemalloc
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

sys.setrecursionlimit(20000)
INF = float("inf")


# ---------- 1. Fila de monedas ----------
def fila_de_monedas(monedas):
    """Resuelve el problema de la fila de monedas usando programación dinámica.

    Idea:
    - F[i] representa el máximo valor que se puede obtener con las primeras i monedas.
    - Para la moneda i, se tiene dos opciones: tomarla o no tomarla.
    - Si la tomamos, no podemos tomar la anterior, por eso el valor es
      monedas[i-1] + F[i-2].
    - Si no la tomamos, el valor es F[i-1].

    La función devuelve: (valor máximo, posiciones elegidas, tabla de resultados).
    """
    n = len(monedas)
    F = [0] * (n + 1)
    if n >= 1:
        F[1] = monedas[0]
    for i in range(2, n + 1):
        F[i] = max(monedas[i - 1] + F[i - 2], F[i - 1])

    # Reconstrucción del subconjunto elegido desde el final hacia el inicio.
    elegidas, i = [], n
    while i >= 1:
        if i == 1 or monedas[i - 1] + F[i - 2] > F[i - 1]:
            elegidas.append(i)
            i -= 2
        else:
            i -= 1
    elegidas.reverse()
    return F[n], elegidas, F


# ---------- 2. Generador de cambio ----------
def generador_de_cambio(denominaciones, cantidad):
    """Calcula la mínima cantidad de monedas para alcanzar una suma exacta.

    Estado:
    - F[i] = número mínimo de monedas necesario para formar i.
    - Si se usa una denominación d, entonces el valor de i se puede formar como
      F[i-d] + 1.

    Se toma el mínimo de todas las posibilidades válidas.
    Devuelve: (mínimo, monedas usadas, tabla de resultados).
    """
    F = [INF] * (cantidad + 1)
    ultima = [None] * (cantidad + 1)
    F[0] = 0
    for i in range(1, cantidad + 1):
        for d in denominaciones:
            if d <= i and F[i - d] + 1 < F[i]:
                F[i] = F[i - d] + 1
                ultima[i] = d
    if F[cantidad] == INF:
        return None, None, F
    usadas, i = [], cantidad
    while i > 0:
        usadas.append(ultima[i])
        i -= ultima[i]
    usadas.sort(reverse=True)
    return F[cantidad], usadas, F


# ---------- 3 y 4. Fibonacci ----------
def fib_memo(n, memo=None):
    """Fibonacci con memoización (top-down).

    Es una estrategia de programación dinámica donde cada valor se calcula
    una sola vez y se guarda en un diccionario para reutilizarlo.
    Complejidad temporal: O(n)
    Complejidad espacial: O(n)
    """
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_tabla(n):
    """Fibonacci con tabulación (bottom-up).

    Se construye la solución de abajo hacia arriba llenando una tabla con
    los resultados anteriores. Es simple y muy eficiente para n grandes.
    Complejidad temporal: O(n)
    Complejidad espacial: O(n)
    """
    if n <= 1:
        return n
    t = [0] * (n + 1)
    t[1] = 1
    for i in range(2, n + 1):
        t[i] = t[i - 1] + t[i - 2]
    return t[n]


def fib_optimizado(n):
    """Fibonacci con espacio constante.

    En lugar de guardar todos los valores, solo se conservan los dos últimos.
    Esto reduce la memoria a O(1) manteniendo la misma complejidad temporal.
    Complejidad temporal: O(n)
    Complejidad espacial: O(1)
    """
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


_llamadas = 0


def fib_recursivo(n):
    """Fibonacci recursivo sin programación dinámica.

    Cada llamada vuelve a calcular subproblemas ya resueltos, lo que genera
    un árbol recursivo muy grande.
    Complejidad temporal: O(2^n)
    Complejidad espacial: O(n) por la profundidad de la recursión.
    """
    global _llamadas
    _llamadas += 1
    if n <= 1:
        return n
    return fib_recursivo(n - 1) + fib_recursivo(n - 2)


def medir_tiempo_ms(func, n, repeticiones=1):
    t = []
    for _ in range(repeticiones):
        t0 = time.perf_counter()
        func(n)
        t.append(time.perf_counter() - t0)
    return sum(t) / len(t) * 1000


def medir_memoria_kb(func, n):
    tracemalloc.start()
    func(n)
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return pico / 1024


def contar_llamadas(n):
    global _llamadas
    _llamadas = 0
    fib_recursivo(n)
    return _llamadas

#interfaz
def parsear_enteros(texto, nombre, minimo=0, permitir_vacio=False):
    """Convierte una cadena como '1, 2, 3' en una lista de enteros.

    Permite separar números por comas o punto y coma, y valida que cada valor
    sea un entero mayor o igual a un mínimo indicado. Si la entrada es inválida,
    lanza ValueError con un mensaje legible para la ventana gráfica.
    """
    texto = texto.strip().replace(";", ",").replace(" ", ",")
    partes = [p for p in texto.split(",") if p != ""]
    if not partes and not permitir_vacio:
        raise ValueError(f"'{nombre}' está vacío. Escribe números separados por comas.")
    valores = []
    for p in partes:
        try:
            v = int(p)
        except ValueError:
            raise ValueError(f"'{nombre}': '{p}' no es un número entero válido.")
        if v < minimo:
            raise ValueError(f"'{nombre}': {v} debe ser mayor o igual que {minimo}.")
        valores.append(v)
    return valores


class VentanaBase(tk.Toplevel):
    """Clase base para todas las ventanas del programa.

    Define la estructura común:
    - área de entrada con campos personalizados
    - botones de acción (predeterminado, calcular, limpiar, cerrar)
    - panel de estado
    - área de texto para mostrar resultados
    - soporte opcional de gráficos con Matplotlib
    """

    TITULO = ""
    DESCRIPCION = ""
    CAMPOS = []          # [(clave, etiqueta, valor_predeterminado)]
    CON_GRAFICA = False

    def __init__(self, master):
        super().__init__(master)
        self.title(self.TITULO)
        self.geometry("1000x700" if self.CON_GRAFICA else "820x640")
        self.entradas = {}

        ttk.Label(self, text=self.TITULO, font=("Segoe UI", 15, "bold")).pack(pady=(10, 2))
        ttk.Label(self, text=self.DESCRIPCION, wraplength=760, justify="center").pack(pady=(0, 8))

        marco = ttk.LabelFrame(self, text="Datos de entrada")
        marco.pack(fill="x", padx=12, pady=4)
        for i, (clave, etiqueta, _) in enumerate(self.CAMPOS):
            ttk.Label(marco, text=etiqueta).grid(row=i, column=0, sticky="w", padx=8, pady=4)
            var = tk.StringVar()
            ttk.Entry(marco, textvariable=var, width=60).grid(row=i, column=1, sticky="ew", padx=8, pady=4)
            self.entradas[clave] = var
        marco.columnconfigure(1, weight=1)

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=12, pady=6)
        ttk.Button(botones, text="⭐ Usar valores predeterminados",
                   command=self.usar_predeterminado).pack(side="left", padx=4)
        ttk.Button(botones, text="▶ Calcular con mis datos",
                   command=self.calcular).pack(side="left", padx=4)
        ttk.Button(botones, text="🧹 Limpiar", command=self.limpiar).pack(side="left", padx=4)
        if self.CON_GRAFICA:
            ttk.Button(botones, text="💾 Guardar gráfica (PNG)",
                       command=self.guardar_grafica).pack(side="left", padx=4)
        ttk.Button(botones, text="Cerrar", command=self.destroy).pack(side="right", padx=4)

        self.estado = tk.StringVar(value="Escribe tus datos o pulsa 'Usar valores predeterminados'.")
        ttk.Label(self, textvariable=self.estado, foreground="#555").pack(anchor="w", padx=14)

        if self.CON_GRAFICA:
            self.figura = Figure(figsize=(9, 4), dpi=100)
            self.canvas_fig = FigureCanvasTkAgg(self.figura, master=self)
            self.canvas_fig.get_tk_widget().pack(fill="both", expand=True, padx=12, pady=4)

        self.crear_extra()

        salida = ttk.Frame(self)
        salida.pack(fill="both", expand=True, padx=12, pady=(4, 12))
        self.texto = tk.Text(salida, height=10 if self.CON_GRAFICA else 14,
                             font=("Consolas", 10), wrap="none")
        sy = ttk.Scrollbar(salida, orient="vertical", command=self.texto.yview)
        sx = ttk.Scrollbar(salida, orient="horizontal", command=self.texto.xview)
        self.texto.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        sy.pack(side="right", fill="y")
        sx.pack(side="bottom", fill="x")
        self.texto.pack(side="left", fill="both", expand=True)

    # --- puntos de extensión ---
    def crear_extra(self):
        """Hook para que cada ventana pueda crear widgets adicionales."""
        pass

    def ejecutar(self):
        """Debe ser implementado por cada subclase con la lógica del algoritmo."""
        raise NotImplementedError

    # --- acciones comunes ---
    def escribir(self, s=""):
        """Añade texto al panel de salida y lo mantiene visible."""
        self.texto.insert("end", s + "\n")
        self.texto.see("end")

    def usar_predeterminado(self):
        """Carga valores de ejemplo en los campos y ejecuta la operación."""
        for clave, _, defecto in self.CAMPOS:
            self.entradas[clave].set(defecto)
        self.calcular()

    def calcular(self):
        """Limpia la salida y ejecuta la lógica principal de la ventana."""
        self.texto.delete("1.0", "end")
        try:
            self.ejecutar()
        except ValueError as e:
            messagebox.showwarning("Dato inválido", str(e), parent=self)
            self.estado.set("⚠ " + str(e))

    def limpiar(self):
        for v in self.entradas.values():
            v.set("")
        self.texto.delete("1.0", "end")
        if self.CON_GRAFICA:
            self.figura.clear()
            self.canvas_fig.draw()
        self.limpiar_extra()
        self.estado.set("Datos limpiados.")

    def limpiar_extra(self):
        pass

    def guardar_grafica(self):
        ruta = filedialog.asksaveasfilename(parent=self, defaultextension=".png",
                                            filetypes=[("PNG", "*.png")])
        if ruta:
            self.figura.savefig(ruta, dpi=150)
            self.estado.set(f"Gráfica guardada en {ruta}")


#monedas
class VentanaFilaMonedas(VentanaBase):
    """Ventana del problema de la fila de monedas.

    El algoritmo selecciona un conjunto de monedas sin que dos de ellas sean
    adyacentes y maximiza el valor total. Esta variante aplica el principio de
    subestructura óptima de la programación dinámica.
    """
    TITULO = "Fila de monedas"
    DESCRIPCION = ("Elige el subconjunto de monedas de mayor valor total sin tomar "
                   "dos monedas adyacentes.   F(n) = max( c_n + F(n-2),  F(n-1) )")
    CAMPOS = [("monedas", "Valores de las monedas (comas):", "5, 1, 2, 10, 6, 2")]

    def crear_extra(self):
        self.lienzo = tk.Canvas(self, height=90, bg="white", highlightthickness=1,
                                highlightbackground="#ccc")
        self.lienzo.pack(fill="x", padx=12, pady=4)

    def limpiar_extra(self):
        self.lienzo.delete("all")

    def dibujar(self, monedas, elegidas):
        self.lienzo.delete("all")
        r, sep, x = 26, 12, 20
        for i, v in enumerate(monedas, start=1):
            color = "#4caf50" if i in elegidas else "#e0e0e0"
            self.lienzo.create_oval(x, 20, x + 2 * r, 20 + 2 * r, fill=color, outline="#555", width=2)
            self.lienzo.create_text(x + r, 20 + r, text=str(v), font=("Segoe UI", 12, "bold"))
            self.lienzo.create_text(x + r, 78, text=f"#{i}", fill="#777")
            x += 2 * r + sep
        self.lienzo.configure(scrollregion=(0, 0, x, 90))

    def ejecutar(self):
        monedas = parsear_enteros(self.entradas["monedas"].get(), "Monedas", minimo=0)
        valor, elegidas, F = fila_de_monedas(monedas)
        self.escribir(f"Monedas: {monedas}\n")
        self.escribir("  i    : " + " ".join(f"{i:>4}" for i in range(len(F))))
        self.escribir("  c_i  : " + " ".join(f"{'-' if i == 0 else monedas[i-1]:>4}" for i in range(len(F))))
        self.escribir("  F(i) : " + " ".join(f"{v:>4}" for v in F))
        self.escribir(f"\nValor máximo        : {valor}")
        self.escribir(f"Posiciones elegidas : {elegidas}")
        self.escribir(f"Monedas elegidas    : {[monedas[i-1] for i in elegidas]}")
        self.dibujar(monedas, elegidas)
        self.estado.set(f"Listo: valor máximo = {valor}  (monedas verdes = elegidas)")



#GENERADOR DE CAMBIO
class VentanaCambio(VentanaBase):
    """Ventana del problema del cambio con mínimo número de monedas.

    Aquí se busca la forma más económica de hacer una cantidad exacta usando
    un conjunto de denominaciones. Los estados representan la cantidad objetivo
    y la decisión de qué moneda conviene usar en cada paso.
    """
    TITULO = "Generador de cambio"
    DESCRIPCION = ("Mínimo número de monedas para formar una cantidad exacta.   "
                   "F(n) = min{ F(n - d_j) } + 1")
    CAMPOS = [("denoms", "Denominaciones (comas):", "1, 5, 10, 25"),
              ("cantidad", "Cantidad a cambiar:", "63")]

    def ejecutar(self):
        denoms = parsear_enteros(self.entradas["denoms"].get(), "Denominaciones", minimo=1)
        cantidad = parsear_enteros(self.entradas["cantidad"].get(), "Cantidad", minimo=0)
        if len(cantidad) != 1:
            raise ValueError("'Cantidad' debe ser un solo número entero.")
        cantidad = cantidad[0]
        if cantidad > 5000:
            raise ValueError("Por legibilidad, la cantidad máxima es 5000.")
        denoms = sorted(set(denoms))

        minimo, usadas, F = generador_de_cambio(denoms, cantidad)
        self.escribir(f"Denominaciones: {denoms}    Cantidad: {cantidad}\n")
        fila_n, fila_f = "  n    : ", "  F(n) : "
        for i, v in enumerate(F):
            fila_n += f"{i:>4}"
            fila_f += f"{'∞' if v == INF else int(v):>4}"
            if (i + 1) % 15 == 0 or i == len(F) - 1:
                self.escribir(fila_n)
                self.escribir(fila_f)
                self.escribir()
                fila_n, fila_f = "  n    : ", "  F(n) : "
        if minimo is None:
            self.escribir("No existe combinación de monedas para esa cantidad.")
            self.estado.set("Sin solución con esas denominaciones.")
        else:
            conteo = {d: usadas.count(d) for d in sorted(set(usadas), reverse=True)}
            self.escribir(f"Mínimo de monedas : {minimo}")
            self.escribir(f"Monedas usadas    : {usadas}")
            self.escribir("Desglose          : " + ", ".join(f"{c} x {d}" for d, c in conteo.items()))
            self.estado.set(f"Listo: mínimo {minimo} monedas.")



#  VENTANA 3: FIBONACCI CON P.D. (TIEMPO Y ESPACIO)

class VentanaFibonacciPD(VentanaBase):
    """Comparativa de tres formas de calcular Fibonacci usando P.D.

    Muestra cómo cambia el rendimiento cuando se usa:
    - memoización
    - tabulación
    - versión optimizada con dos variables
    """
    TITULO = "Fibonacci con Programación Dinámica: tiempo y espacio"
    DESCRIPCION = ("Compara memoización, tabulación y la versión de espacio O(1). "
                   "Mide tiempo (ms) y memoria pico (KB). n máximo: 5000.")
    CAMPOS = [("ns", "Valores de n (comas):", "100, 250, 500, 750, 1000, 1500, 2000, 3000")]
    CON_GRAFICA = True

    def ejecutar(self):
        ns = sorted(set(parsear_enteros(self.entradas["ns"].get(), "Valores de n", minimo=1)))
        if ns[-1] > 5000:
            raise ValueError("El valor máximo de n permitido es 5000.")
        variantes = {"Memoización O(n)": fib_memo,
                     "Tabulación O(n)": fib_tabla,
                     "Optimizada O(1) espacio": fib_optimizado}
        res = {nom: {"t": [], "m": []} for nom in variantes}

        self.escribir(f"{'n':>6} | {'Variante':<26} | {'Tiempo (ms)':>12} | {'Memoria pico (KB)':>18}")
        self.escribir("-" * 72)
        for n in ns:
            for nom, f in variantes.items():
                t = medir_tiempo_ms(f, n, repeticiones=5)
                m = medir_memoria_kb(f, n)
                res[nom]["t"].append(t)
                res[nom]["m"].append(m)
                self.escribir(f"{n:>6} | {nom:<26} | {t:>12.4f} | {m:>18.2f}")
        valor = str(fib_optimizado(ns[-1]))
        if len(valor) > 60:
            valor = valor[:30] + "..." + valor[-20:]
        self.escribir(f"\nFib({ns[-1]}) = {valor}")

        self.figura.clear()
        ax1, ax2 = self.figura.subplots(1, 2)
        for nom in variantes:
            ax1.plot(ns, res[nom]["t"], marker="o", label=nom)
            ax2.plot(ns, res[nom]["m"], marker="s", label=nom)
        ax1.set(title="TIEMPO", xlabel="n", ylabel="ms")
        ax2.set(title="ESPACIO", xlabel="n", ylabel="Memoria pico (KB)")
        for ax in (ax1, ax2):
            ax.grid(alpha=0.3)
            ax.legend(fontsize=8)
        self.figura.suptitle("Fibonacci con P. Dinámica")
        self.figura.tight_layout()
        self.canvas_fig.draw()
        self.estado.set("Listo. Puedes guardar la gráfica con el botón PNG.")


#  VENTANA 4: COMPARATIVA SIN P.D. vs CON P.D.
class VentanaComparativa(VentanaBase):
    """Muestra la diferencia entre una solución recursiva ingenua y una solución DP.

    La finalidad es evidenciar por qué la programación dinámica evita recalcular
    los mismos subproblemas. El algoritmo recursivo crece exponencialmente, mientras
    la versión con tabla mantiene un coste lineal.
    """
    TITULO = "Comparativa Fibonacci: sin P.D. vs con P.D."
    DESCRIPCION = ("El recursivo ingenuo es O(2^n): se limita a n ≤ 38 para no congelar el equipo "
                   "(n=35 tarda ~2 s; n≥36 puede tardar bastante).")
    CAMPOS = [("ns", "Valores de n (comas, máx. 38):", "5, 8, 11, 14, 17, 20, 23, 26, 29, 32")]
    CON_GRAFICA = True

    def crear_extra(self):
        self.cola = queue.Queue()
        self.ocupado = False

    def ejecutar(self):
        if self.ocupado:
            raise ValueError("Ya hay un cálculo en curso, espera a que termine.")
        ns = sorted(set(parsear_enteros(self.entradas["ns"].get(), "Valores de n", minimo=1)))
        if ns[-1] > 38:
            raise ValueError("El recursivo sin P.D. solo se permite hasta n = 38.")
        self.ocupado = True
        self.estado.set("⏳ Calculando... (la ventana sigue activa)")
        threading.Thread(target=self._trabajo, args=(ns,), daemon=True).start()
        self.after(150, self._revisar)

    def _trabajo(self, ns):
        datos = {"n": ns, "t_rec": [], "t_pd": [], "calls": [], "m_rec": [], "m_pd": []}
        for n in ns:
            datos["t_rec"].append(medir_tiempo_ms(fib_recursivo, n))
            datos["t_pd"].append(medir_tiempo_ms(fib_tabla, n, repeticiones=20))
            datos["calls"].append(contar_llamadas(n) if n <= 32 else 2 * fib_optimizado(n + 1) - 1)
            datos["m_rec"].append(medir_memoria_kb(fib_recursivo, n) if n <= 30 else float("nan"))
            datos["m_pd"].append(medir_memoria_kb(fib_tabla, n))
        self.cola.put(datos)

    def _revisar(self):
        try:
            d = self.cola.get_nowait()
        except queue.Empty:
            if self.winfo_exists():
                self.after(150, self._revisar)
            return
        self.ocupado = False
        if self.winfo_exists():
            self._mostrar(d)

    def _mostrar(self, d):
        ns = d["n"]
        self.escribir(f"{'n':>4} | {'Recursivo (ms)':>15} | {'Llamadas':>13} | {'P.D. (ms)':>10} | {'Aceleración':>12}")
        self.escribir("-" * 66)
        for i, n in enumerate(ns):
            acel = d["t_rec"][i] / d["t_pd"][i] if d["t_pd"][i] > 0 else float("inf")
            self.escribir(f"{n:>4} | {d['t_rec'][i]:>15.4f} | {d['calls'][i]:>13} | "
                          f"{d['t_pd'][i]:>10.5f} | {acel:>11.0f}x")
        self.escribir("\nNota: memoria del recursivo medida solo para n ≤ 30 (tracemalloc es lento).")

        self.figura.clear()
        ax1, ax2, ax3 = self.figura.subplots(1, 3)
        ax1.plot(ns, d["t_rec"], "r-o", label="Sin P.D. O(2ⁿ)")
        ax1.plot(ns, d["t_pd"], "g-o", label="Con P.D. O(n)")
        ax1.set(title="Tiempo", xlabel="n", ylabel="ms")
        ax2.semilogy(ns, d["t_rec"], "r-o", label="Sin P.D.")
        ax2.semilogy(ns, d["t_pd"], "g-o", label="Con P.D.")
        ax2.set(title="Tiempo (log)", xlabel="n", ylabel="ms (log)")
        ax3.plot(ns, d["m_rec"], "r-s", label="Sin P.D.")
        ax3.plot(ns, d["m_pd"], "g-s", label="Con P.D.")
        ax3.set(title="Espacio (pico)", xlabel="n", ylabel="KB")
        for ax in (ax1, ax2, ax3):
            ax.grid(alpha=0.3)
            ax.legend(fontsize=8)
        self.figura.suptitle("Fibonacci: sin P.D. vs con P.D.")
        self.figura.tight_layout()
        self.canvas_fig.draw()
        self.estado.set("Listo. Puedes guardar la gráfica con el botón PNG.")


#  MENÚ PRINCIPAL
class Menu(tk.Tk):
    """Ventana principal que permite elegir la herramienta a utilizar.

    Cada opción abre una subventana con una tarea específica de programación
    dinámica. Esta estructura facilita probar varios algoritmos dentro del mismo
    programa sin tener que ejecutar archivos separados.
    """
    def __init__(self):
        super().__init__()
        self.title("Programación Dinámica - Menú principal")
        self.geometry("460x420")
        self.resizable(False, False)
        ttk.Label(self, text="Programación Dinámica", font=("Segoe UI", 18, "bold")).pack(pady=(18, 4))
        ttk.Label(self, text="Elige qué herramienta quieres usar:").pack(pady=(0, 12))

        opciones = [("🪙  Fila de monedas", VentanaFilaMonedas),
                    ("💱  Generador de cambio", VentanaCambio),
                    ("📈  Fibonacci con P.D. (tiempo y espacio)", VentanaFibonacciPD),
                    ("⚖️  Comparativa: sin P.D. vs con P.D.", VentanaComparativa)]
        for texto, clase in opciones:
            ttk.Button(self, text=texto, width=44,
                       command=lambda c=clase: c(self)).pack(pady=6, ipady=8)
        ttk.Button(self, text="Salir", command=self.destroy).pack(pady=(14, 0))


if __name__ == "__main__":
    Menu().mainloop()
