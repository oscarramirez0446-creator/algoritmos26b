import tkinter as tk
<<<<<<< HEAD
#import matplotlib.pyplot as plt
#pip install matplotlib

#x=[3, 4 ,5, 15, 22]
#y=[10,40,625,700]
#plt.plot(x,y)
#plt.scatter(x,y)
#plt.bar(x,y)
#plt.title("mi primera grafica")
#plt.xlabel("eje x")
#plt.ylabel("eje y")
=======
import matplotlib.pyplot as plt
#pip install matplotlib

x=[3, 4 ,5, 15, 22]
y=[10,40,625,700]
plt.plot(x,y)
plt.scatter(x,y)
plt.bar(x,y)
plt.title("mi primera grafica")
plt.xlabel("eje x")
plt.ylabel("eje y")
>>>>>>> b040627ac8db5c325efb9f45a99bde7f86b55dff

def saludar():
    nombre =entrada.get().strip()
    if not nombre:
        nombre = "mundo"
<<<<<<< HEAD
    lbl.config(text=f"Hola soy Oscar saludos, {nombre}")
=======
    lbl.config(text=f"Hola Oscar, {nombre}")
>>>>>>> b040627ac8db5c325efb9f45a99bde7f86b55dff
root = tk.Tk()
root.title("Saludador")
root.geometry("360x220")

lbl =tk.Label(root, text="Eh compa, escribe tu nombre y presiona el boton",background="red", foreground="pink")
lbl.pack(pady=10)
entrada = tk.Entry(root)
entrada.pack(pady=10)
bot = tk.Button(root, text="puchale aqui mero", command=saludar)
bot.pack(pady=10)







root.mainloop()
plt.show()