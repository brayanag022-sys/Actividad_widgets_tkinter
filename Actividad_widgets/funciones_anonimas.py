import tkinter as Ventana
from tkinter import messagebox

def inicio_sesion(dato):
    # messagebox 
    messagebox.showinfo(title="INICIO DE SESION",message="Se ha iniciado sesion con exito")
    print("Se ha iniciado la sesion del usuario")
    print("Usuario:", dato.get())
#crear la ventana
obj_ventana = Ventana.Tk()
obj_ventana.title("Inicio de sesion")
obj_ventana.geometry("800x800")
obj_ventana.config(bg="sky blue") 

#----------crear los widget -- elementos de interaccion con el usuario -----------
# frame ---> contenedor para organizar los widgets del formulario
frame_formulario = Ventana.Frame(obj_ventana, bg="#e0f4ff", padx=20, pady=20)
frame_formulario.pack()

# label y entry (usuario)
label_usuario=Ventana.Label(frame_formulario, text="¿Cual es tu nombre de usuario?", bg="#e0f4ff")
label_usuario.pack()
entry_usuario=Ventana.Entry(frame_formulario)
entry_usuario.pack()

# label y entry (contraseña)
label_contraseña = Ventana.Label(frame_formulario, text="¿Cual es tu contraseña?", bg="#e0f4ff")
label_contraseña.pack()
entry_contraseña = Ventana.Entry(frame_formulario)
entry_contraseña.pack()

# radiobutton (genero)
label_genero = Ventana.Label(frame_formulario, text="Seleccione su genero", bg="#e0f4ff")
label_genero.pack()
opcion = Ventana.IntVar()
radiobutton_genero1 = Ventana.Radiobutton(frame_formulario, text="Masculino", variable=opcion, value=1, bg="#e0f4ff")
radiobutton_genero2 = Ventana.Radiobutton(frame_formulario, text="Femenino", variable=opcion, value=2, bg="#e0f4ff")
radiobutton_genero1.pack()
radiobutton_genero2.pack()

# menubutton
menubutton = Ventana.Menubutton(frame_formulario, text="Seleccione su lugar favorito para ir de viaje (haga clic aqui)")
menubutton.pack()
menu = Ventana.Menu(menubutton)
menubutton.config(menu=menu)
menu.add_command(label="Inglaterra")
menu.add_command(label="Paris")
menu.add_command(label="Roma")
menu.add_command(label="Noruega")

# listbox
label_estacion = Ventana.Label(frame_formulario, text="¿Cual es tu estación favorita?", bg="#e0f4ff")
label_estacion.pack()
lista = Ventana.Listbox(frame_formulario, width=10, height=3)
lista.pack()
lista.insert(1, "Verano")
lista.insert(2, "Primavera")
lista.insert(3, "Invierno")

# checkbutton
checkbutton_termino = Ventana.BooleanVar()
checkbutton_terminos = Ventana.Checkbutton(frame_formulario, text="¿Acepto terminos y condiciones?", variable=checkbutton_termino, bg="#e0f4ff")
checkbutton_terminos.pack()

# message 
mensaje = Ventana.Message(frame_formulario, text="Complete el formulario para registrarse en el sistema", bg="#e0f4ff")
mensaje.pack()

# button
boton_inicio=Ventana.Button(frame_formulario, text="Iniciar Sesion", command=lambda: inicio_sesion(entry_usuario))
boton_inicio.pack()

# canvas
canvas = Ventana.Canvas(obj_ventana, width=300, height=200, bg="white")
canvas.pack()

canvas.create_rectangle(50, 50, 150, 120, fill="gray")
canvas.create_oval(170, 50, 250, 130, fill="blue")
canvas.create_text(150, 170, text="figuras geometricas")

obj_ventana.mainloop()