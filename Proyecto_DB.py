import tkinter as tk
from tkinter import ttk, messagebox, font
import sqlite3


COLOR_FONDO = "#c5c5c5"
COLOR_FONDO_FRAME = "#7c7c7c"
COLOR_TITULO = "#34495e"
COLOR_TEXTO = "#ffffff"
COLOR_TEXTO_NEGRO = "#000000"
COLOR_BOTON = "#34495e"
COLOR_BOTON_SALIR = "#770606"
COLOR_BOTON_TEXTO = "#FFFFFF"
COLOR_BOTON__TEXTO_SALIR = "#FFFFFF"


DB_PROYECTO = "proyecto2.db"


def inicializar_db():
    with sqlite3.connect(DB_PROYECTO) as cx:
        cursor = cx.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alumno (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Nombre TEXT NOT NULL,
            Correo_electrónico TEXT NOT NULL)
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS curso (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Nombre TEXT NOT NULL,
            Descripción TEXT NOT NULL)
        """)


def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    ancho_pantalla = ventana.winfo_screenwidth()
    alto_pantalla = ventana.winfo_screenheight()
    x = (ancho_pantalla // 2) - (ancho // 2)
    y = (alto_pantalla // 3) - (alto // 3)
    ventana.geometry(f'{ancho}x{alto}+{x}+{y}')


def gestion_alumno():
    ventana_alumno = tk.Toplevel(ventana)
    ventana_alumno.configure(bg=COLOR_FONDO)
    ventana_alumno.title("Gestión de Alumnos")
    centrar_ventana(ventana_alumno, 750, 500)
    ventana_alumno.transient(ventana)
    ventana_alumno.grab_set()

    fuente_botones_internos = font.Font(family="Verdana", size=10, weight="bold")

    frame_form = tk.LabelFrame(ventana_alumno, text=" Datos del Alumno ", 
                               bg=COLOR_FONDO, fg=COLOR_TEXTO_NEGRO, font=("Segoe UI", 11))
    frame_form.pack(pady=15, padx=20, fill="x")

    tk.Label(frame_form, bg=COLOR_FONDO, font=fuente_botones_internos, text="Nombre y Apellidos:").grid(
        row=0, column=0, padx=5, pady=5, sticky="e")
    entrada_nombre = tk.Entry(frame_form, width=40)
    entrada_nombre.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(frame_form, bg=COLOR_FONDO, font=fuente_botones_internos, text="Email:").grid(
        row=1, column=0, padx=5, pady=5, sticky="e")
    entrada_email = tk.Entry(frame_form, width=40)
    entrada_email.grid(row=1, column=1, padx=5, pady=5)

    botones = tk.Frame(ventana_alumno, bg=COLOR_FONDO)
    botones.pack(pady=5)

    frame_tabla = tk.Frame(ventana_alumno)
    frame_tabla.pack(pady=10, padx=20, fill="both", expand=True)

    style = ttk.Style()    
    style.configure("Treeview", font=("Verdana", 10), rowheight=25)    
    style.configure("Treeview.Heading", font=("Verdana", 11, "bold"))

    scrollbar = tk.Scrollbar(frame_tabla, orient=tk.VERTICAL)
    tree = ttk.Treeview(frame_tabla, columns=("ID", "Nombre", "Email"), show="headings", yscrollcommand=scrollbar.set)
    scrollbar.config(command=tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    tree.pack(side=tk.LEFT, fill="both", expand=True)

    tree.heading("ID", text="ID")
    tree.column("ID", width=5, anchor="center")
    tree.heading("Nombre", text="Nombre y Apellidos")
    tree.column("Nombre", width=250)
    tree.heading("Email", text="Email")
    tree.column("Email", width=250)

    with sqlite3.connect(DB_PROYECTO) as cx:
        cursor = cx.cursor()
        cursor.execute("SELECT * FROM alumno")
        datos = cursor.fetchall()
        for dato in datos:
            tree.insert("", "end", values=dato)

    def limpiar_formulario():
        entrada_nombre.delete(0, tk.END)
        entrada_email.delete(0, tk.END)
        entrada_nombre.focus()

    def guardar_alumno():
        nombre = entrada_nombre.get().strip()
        email = entrada_email.get().strip()
        
        if not nombre or not email:
            messagebox.showwarning("Campos vacíos", "Por favor, rellene los campos.", parent=ventana_alumno)
            return
        
        with sqlite3.connect(DB_PROYECTO) as cx:
            cursor = cx.cursor()
            cursor.execute("INSERT INTO alumno (Nombre, Correo_electrónico) VALUES (?, ?)", (nombre, email))
            nuevo_id = cursor.lastrowid

        tree.insert("", "end", values=(nuevo_id, nombre, email))
        limpiar_formulario()

    def borrar_alumno():
        seleccion = tree.selection()
        if not seleccion:
            messagebox.showwarning("Sin selección", "Seleccione un alumno para borrar.", parent=ventana_alumno)
            return
        
        item = tree.item(seleccion[0])
        borrar_id = item['values'][0]

        confirmar = messagebox.askyesno("Confirmar", "¿Eliminar alumno permanentemente?", parent=ventana_alumno)
        if confirmar:
            with sqlite3.connect(DB_PROYECTO) as cx:
                cursor = cx.cursor()
                cursor.execute("DELETE FROM alumno WHERE ID = ?", (borrar_id,))
            
            tree.delete(seleccion[0])
            messagebox.showinfo("Borrado", "Alumno eliminado.", parent=ventana_alumno)

    tk.Button(botones, text="💾 Guardar", bg=COLOR_BOTON, fg=COLOR_TEXTO, 
              font=fuente_botones_internos, command=guardar_alumno).pack(side=tk.LEFT, padx=10)
    tk.Button(botones, text="🗑 Borrar", bg=COLOR_BOTON, fg=COLOR_TEXTO, 
              font=fuente_botones_internos, command=borrar_alumno).pack(side=tk.LEFT, padx=10)
    tk.Button(botones, text="🧹 Limpiar", bg=COLOR_BOTON, fg=COLOR_TEXTO, 
              font=fuente_botones_internos, command=limpiar_formulario).pack(side=tk.LEFT, padx=10)
    tk.Button(botones, text="❌ Cerrar", bg=COLOR_BOTON_SALIR, fg=COLOR_TEXTO, 
              font=fuente_botones_internos, command=ventana_alumno.destroy).pack(side=tk.LEFT, padx=50)
    

def gestion_curso():
    ventana_curso = tk.Toplevel(ventana)
    ventana_curso.configure(bg=COLOR_FONDO)
    ventana_curso.title("Gestión de Cursos")
    centrar_ventana(ventana_curso, 750, 500)
    ventana_curso.transient(ventana)
    ventana_curso.grab_set()

    fuente_botones_internos = font.Font(family="Verdana", size=10, weight="bold")

    frame_form = tk.LabelFrame(ventana_curso, text=" Datos del Curso ", 
                               bg=COLOR_FONDO, fg=COLOR_TEXTO_NEGRO, font=("Segoe UI", 11))
    frame_form.pack(pady=15, padx=20, fill="x")

    tk.Label(frame_form, bg=COLOR_FONDO, font=fuente_botones_internos, text="Curso:").grid(
        row=0, column=0, padx=5, pady=5, sticky="e")
    entrada_nombre = tk.Entry(frame_form, width=40)
    entrada_nombre.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

    tk.Label(frame_form, bg=COLOR_FONDO, font=fuente_botones_internos, text="Descripción:").grid(
        row=1, column=0, padx=5, pady=5, sticky="e")
    entrada_descripcion = tk.Text(frame_form, width=40, height=3, font="TkDefaultFont")
    entrada_descripcion.grid(row=1, column=1, padx=5, pady=5)

    botones = tk.Frame(ventana_curso, bg=COLOR_FONDO)
    botones.pack(pady=5)

    frame_tabla = tk.Frame(ventana_curso)
    frame_tabla.pack(pady=10, padx=20, fill="both", expand=True)

    style = ttk.Style()    
    style.configure("Treeview", font=("Verdana", 10), rowheight=25)    
    style.configure("Treeview.Heading", font=("Verdana", 11, "bold"))

    scrollbar = tk.Scrollbar(frame_tabla, orient=tk.VERTICAL)
    tree = ttk.Treeview(frame_tabla, columns=("ID", "Nombre", "Descripción"), show="headings", yscrollcommand=scrollbar.set)
    scrollbar.config(command=tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    tree.pack(side=tk.LEFT, fill="both", expand=True)

    tree.heading("ID", text="ID")
    tree.column("ID", width=5, anchor="center")
    tree.heading("Nombre", text="Curso")
    tree.column("Nombre", width=100)    
    tree.heading("Descripción", text="Descripción")
    tree.column("Descripción", width=400)

    with sqlite3.connect(DB_PROYECTO) as cx:
        cursor = cx.cursor()
        cursor.execute("SELECT * FROM curso")
        datos = cursor.fetchall()
        for dato in datos:
            tree.insert("", "end", values=dato)

    def limpiar_formulario():
        entrada_nombre.delete(0, tk.END)
        entrada_descripcion.delete("1.0", tk.END)
        entrada_nombre.focus()

    def guardar_curso():
        nombre = entrada_nombre.get().strip()
        descripcion = entrada_descripcion.get("1.0", "end-1c").strip()

        if not nombre or not descripcion:
            messagebox.showwarning("Campo vacío", "Por favor, rellene todos los campos.", parent=ventana_curso)
            return
        
        with sqlite3.connect(DB_PROYECTO) as cx:
            cursor = cx.cursor()
            cursor.execute("INSERT INTO curso (Nombre, Descripción) VALUES (?, ?)", (nombre, descripcion))
            nuevo_id = cursor.lastrowid

        tree.insert("", "end", values=(nuevo_id, nombre, descripcion))
        limpiar_formulario()

    def borrar_curso():
        seleccion = tree.selection()
        if not seleccion:
            messagebox.showwarning("Sin selección", "Seleccione un curso para borrar.", parent=ventana_curso)
            return
        
        item = tree.item(seleccion[0])
        id_borrar = item['values'][0]

        confirmar = messagebox.askyesno("Confirmar", "¿Borrar curso seleccionado?", parent=ventana_curso)
        if confirmar:
            with sqlite3.connect(DB_PROYECTO) as cx:
                cursor = cx.cursor()
                cursor.execute("DELETE FROM curso WHERE ID = ?", (id_borrar,))
            
            tree.delete(seleccion[0])
            messagebox.showinfo("Borrado", "Curso eliminado.", parent=ventana_curso)

    tk.Button(botones, text="💾 Guardar Curso", bg=COLOR_BOTON, fg=COLOR_TEXTO, 
              font=fuente_botones_internos, command=guardar_curso).pack(side=tk.LEFT, padx=10)
    tk.Button(botones, text="🗑 Borrar seleccionado", bg= COLOR_BOTON, fg=COLOR_TEXTO, 
              font=fuente_botones_internos, command=borrar_curso).pack(side=tk.LEFT, padx=10)
    tk.Button(botones, text="🧹 Limpiar formulario", bg=COLOR_BOTON, fg=COLOR_TEXTO, 
              font=fuente_botones_internos, command=limpiar_formulario).pack(side=tk.LEFT, padx=10)
    tk.Button(botones, text="❌ Cerrar", bg=COLOR_BOTON_SALIR, fg=COLOR_TEXTO, 
              font=fuente_botones_internos, command=ventana_curso.destroy).pack(side=tk.LEFT, padx=60)
    

def gestion_tareas():
    ventana_tareas = tk.Toplevel(ventana)
    ventana_tareas.configure(bg=COLOR_FONDO)
    ventana_tareas.title("Gestión de Tareas")
    centrar_ventana(ventana_tareas, 500, 300)
    ventana_tareas.transient(ventana)
    ventana_tareas.grab_set()
    messagebox.showinfo("En desarrollo", "Disponible próximamente")
    ventana_tareas.destroy()


def gestion_entregas():
    ventana_entregas = tk.Toplevel(ventana)
    ventana_entregas.configure(bg=COLOR_FONDO)
    ventana_entregas.title("Gestión de Entregas")
    centrar_ventana(ventana_entregas, 500, 300)
    ventana_entregas.transient(ventana)
    ventana_entregas.grab_set()
    messagebox.showinfo("En desarrollo", "Disponible próximamente")
    ventana_entregas.destroy()


if __name__ == "__main__":
    inicializar_db()
    ventana = tk.Tk()
    ventana.configure(bg=COLOR_FONDO)
    ventana.title("Gestor Académico")
    centrar_ventana(ventana, 550, 350)
    fuente_titulo = font.Font(family="Verdana", size=20, weight="bold")
    fuente_botones_menu = font.Font(family="Verdana", size=14)
    fuente_botones_salir = font.Font(family="Verdana", size=12)

    titulo = tk.Label(ventana, text="🎓 GESTOR ACADÉMICO", font=fuente_titulo, fg=COLOR_TEXTO, bg=COLOR_TITULO)
    titulo.pack(side=tk.TOP, fill=tk.X, ipady=15, pady=20)
    
    frame_grid = tk.Frame(ventana, bg=COLOR_FONDO)
    frame_grid.pack(pady=10)
    frame_grid.columnconfigure(0, weight=1)
    frame_grid.columnconfigure(1, weight=1)

    tk.Button(frame_grid, text="👤 Gestionar Alumnos", command=gestion_alumno, bg=COLOR_BOTON, fg=COLOR_BOTON_TEXTO,
               font=fuente_botones_menu).grid(row=0, column=0, padx=20, pady=10, sticky="ew")
    tk.Button(frame_grid, text="📖 Gestionar Cursos", command=gestion_curso, bg=COLOR_BOTON, fg=COLOR_BOTON_TEXTO,
               font=fuente_botones_menu).grid(row=1, column=0, padx=20, pady=10, sticky="ew")
    tk.Button(frame_grid, text="📝 Gestionar Tareas", command=gestion_tareas, bg=COLOR_BOTON, fg=COLOR_BOTON_TEXTO,
               font=fuente_botones_menu).grid(row=0, column=1, padx=20, pady=10, sticky="ew")
    tk.Button(frame_grid, text="📤 Gestionar Entregas", command=gestion_entregas, bg=COLOR_BOTON, fg=COLOR_BOTON_TEXTO,
               font=fuente_botones_menu).grid(row=1, column=1, padx=20, pady=10, sticky="ew")
    tk.Button(ventana, text="❌ Salir del Programa", command=ventana.destroy, bg=COLOR_BOTON_SALIR,
               fg=COLOR_BOTON__TEXTO_SALIR, font=fuente_botones_salir).pack(pady=30, ipadx=10)

    ventana.mainloop()