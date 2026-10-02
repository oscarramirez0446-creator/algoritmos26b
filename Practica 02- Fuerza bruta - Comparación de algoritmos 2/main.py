import tkinter as tk
import matplotlib.pyplot as plt
import benchmark

def iniciar_analisis():
   
    (sizes, selection_times, bubble_times, insert_times, 
     gnome_times, exchange_times, stooge_times) = benchmark.ejecutar_mediciones()
    
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, selection_times, marker='o', label='Selection Sort')
    plt.plot(sizes, bubble_times, marker='s', label='Bubble Sort')
    plt.plot(sizes, insert_times, marker='^', label='Insertion Sort')
    plt.plot(sizes, gnome_times, marker='d', label='Gnome Sort')
    plt.plot(sizes, exchange_times, marker='x', label='Exchange Sort')
    plt.plot(sizes, stooge_times, marker='*', label='Stooge Sort')

    plt.title('Práctica: Comparación de 6 Algoritmos de Fuerza Bruta')
    plt.xlabel('Cantidad de elementos (N)')
    plt.ylabel('Tiempo de ejecución (segundos)')
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    ventana = tk.Tk()
    ventana.title("Benchmark de Ordenamiento")
    ventana.geometry("350x150")
    
    lbl = tk.Label(ventana, text="Comparador de Algoritmos", font=("Helvetica", 14))
    lbl.pack(pady=20)
    
    btn = tk.Button(ventana, text="Ejecutar Benchmark", command=iniciar_analisis, bg="lightblue", font=("Helvetica", 12))
    btn.pack()
    
    ventana.mainloop()