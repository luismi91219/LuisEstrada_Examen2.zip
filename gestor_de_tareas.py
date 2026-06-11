import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from io import open



class Tarea:
    def __init__(self, titulo, descripcion, urgencia='Normal'):
        self.__urgencia = urgencia
        self.__titulo = titulo
        self.__descripcion = descripcion
        self.__estado = 'Pendiente'
        self.__fecha_creacion = datetime.now().strftime('%d/%m/%Y')

    def Urgencia(self):
        return self.__urgencia

    def Titulo(self):
        return self.__titulo
    
    def Descripcion(self):
        return self.__descripcion
    
    def Estado(self):
        return self.__estado

    def FechaCreacion(self):
        return self.__fecha_creacion
    
    def MarcarComoCompletada1(self):
        self.__estado = 'Completada'

    def __str__(self):
        return f'{self.Urgencia()} | {self.Titulo()} | {self.Descripcion()} | {self.Estado()} | {self.FechaCreacion()}'


class TareaUrgente(Tarea):
    def __init__(self, titulo, descripcion):
        super().__init__(titulo, descripcion, 'Urgente')

    def __str__(self):
        return f'{self.Urgencia()} | {self.Titulo()} | {self.Descripcion()} | {self.Estado()} | {self.FechaCreacion()}'


class GestionarTareas:
    def __init__(self, entry_titulo, entry_descripcion, tarea_urgente, listbox_tareas):
        self.entry_titulo = entry_titulo
        self.entry_descripcion = entry_descripcion
        self.tarea_urgente = tarea_urgente
        self.listbox_tareas = listbox_tareas
        self.lista_tareas = []
        self.Input()

    def AgregarTarea(self):
        if self.entry_titulo.get() != '' and self.entry_descripcion.get() != '':
            if self.tarea_urgente.get() == False:
                objeto_tarea = Tarea(self.entry_titulo.get(), self.entry_descripcion.get())
                self.lista_tareas.append(objeto_tarea)
                self.listbox_tareas.insert(tk.END, str(objeto_tarea))
            else:
                objeto_tarea_urgente = TareaUrgente(self.entry_titulo.get(), self.entry_descripcion.get())
                self.lista_tareas.append(objeto_tarea_urgente)
                self.listbox_tareas.insert(tk.END, str(objeto_tarea_urgente))
            self.entry_titulo.delete(0, tk.END)
            self.entry_descripcion.delete(0, tk.END)
            self.tarea_urgente.set(False)
            self.Output()
        else:
            messagebox.showerror('Error', 'Ingrese el titulo y la descripcion')
        
    def MarcarComoCompletada2(self):
        try:
            seleccion1 = self.listbox_tareas.curselection()[0]
            seleccion2 = self.lista_tareas[seleccion1]
            seleccion2.MarcarComoCompletada1()
            self.listbox_tareas.delete(seleccion1)
            self.listbox_tareas.insert(seleccion1, str(seleccion2))
            self.Output()
        except IndexError:
            messagebox.showerror('Error', 'Seleccione una tarea')

    def EliminarTarea(self):
        try:
            seleccion = self.listbox_tareas.curselection()[0]
            del self.lista_tareas[seleccion]
            self.listbox_tareas.delete(seleccion)
            self.Output()
        except IndexError:
            messagebox.showerror('Error', 'Seleccione una tarea')

    def Output(self):
        archivo = open('gestor_de_tareas.txt', 'w')
        for linea1 in self.lista_tareas:
            archivo.write(f'{linea1.Urgencia()} | {linea1.Titulo()} | {linea1.Descripcion()} | {linea1.Estado()} | {linea1.FechaCreacion()}\n')
        archivo.close()

    def Input(self):
        archivo = open('gestor_de_tareas.txt', 'r')
        for linea2 in archivo:
            lineas = linea2.strip()
            if lineas:
                caracteristicas = lineas.split(' | ')
                urgencia, titulo, descripcion, estado, fecha_creacion = caracteristicas
                if urgencia == 'Normal':
                    objeto_tarea = Tarea(titulo, descripcion)
                else:
                    objeto_tarea = TareaUrgente(titulo, descripcion)
                objeto_tarea._Tarea__estado = estado
                objeto_tarea._Tarea__fecha_creacion = fecha_creacion
                self.lista_tareas.append(objeto_tarea)
                self.listbox_tareas.insert(tk.END, str(objeto_tarea))
        archivo.close()
            


ventana = tk.Tk()

ventana.title('Gestor de tareas')
ventana.config(bg='black')


label_titulo = tk.Label(ventana, text='Titulo', bg='black', fg='white')
label_titulo.grid(row=0, column=0, padx=10, pady=10)

entry_titulo = tk.Entry(ventana, width=80)
entry_titulo.grid(row=0, column=1, padx=10, pady=10)


label_descripcion = tk.Label(ventana, text='Descripcion', bg='black', fg='white')
label_descripcion.grid(row=1, column=0, padx=10, pady=10)

entry_descripcion = tk.Entry(ventana, width=80)
entry_descripcion.grid(row=1, column=1, padx=10, pady=10)


tarea_urgente = tk.BooleanVar()

checkbutton_tarea_urgente = tk.Checkbutton(ventana, text='Tarea urgente', variable=tarea_urgente)
checkbutton_tarea_urgente.grid(row=2, column=0, padx=10, pady=10)


label_tareas = tk.Label(ventana, text='Tareas', bg='black', fg='white')
label_tareas.grid(row=3, column=0, padx=10, pady=10)

listbox_tareas = tk.Listbox(ventana, width=80)
listbox_tareas.grid(row=3, column=1, padx=10, pady=10)


objeto_gestionar_tareas = GestionarTareas(entry_titulo, entry_descripcion, tarea_urgente, listbox_tareas)


button_agregar_tarea = tk.Button(ventana, text='Agregar tarea', command=objeto_gestionar_tareas.AgregarTarea)
button_agregar_tarea.grid(row=2, column=1, padx=10, pady=10)

button_marcar_como_completada = tk.Button(ventana, text='Marcar como completada', command=objeto_gestionar_tareas.MarcarComoCompletada2)
button_marcar_como_completada.grid(row=4, column=0, padx=10, pady=10)

button_eliminar_tarea = tk.Button(ventana, text='Eliminar tarea', command=objeto_gestionar_tareas.EliminarTarea)
button_eliminar_tarea.grid(row=4, column=1, padx=10, pady=10)


ventana.mainloop()