import tkinter as tk
from tkinter import filedialog, messagebox
import Bot
# ---------------------------
# INTERFAZ GRAFICA 
# ---------------------------

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Registro de Tutorías - TEC")
        self.frame = tk.Frame(root, padx=15, pady=15)
        self.frame.pack()
        self.perfil = None


        tk.Button(self.frame, text="Perfil", command=self.cargar_perfil)\
            .grid(row=0,column=0, sticky="W")
      
        tk.Button(self.frame , text="Registrar Asistencia", command=self.registrar)\
            .grid(row=4, column=1)
    

        tk.Label(self.frame, text="Fecha (YYYY-MM-DD):").grid(row=2, column=0, sticky="w")
        self.entry_fecha = tk.Entry(self.frame, width=30)
        self.entry_fecha.grid(row=2, column=1)

        tk.Label(self.frame, text="Contrasena").grid(row=3, column=0, sticky="w")
        self.entry_fecha = tk.Entry(self.frame, width=30)
        self.entry_fecha.grid(row=3, column=1)
    
      
        # ----- Lista -----
        self.lista_frame = tk.Frame(self.root)
        self.lista_frame.pack(pady=10)

        self.check_vars = []
        self.student_checks = []

    def cargar_perfil(self):
        self.perfil = tk.Toplevel(self.root)
        self.perfil.title("perfil de tutor")
        self.frame_perfil = tk.Frame(self.perfil, padx=15, pady=15)
        self.frame_perfil.pack()
             # ----- Campos básicos -----
        tk.Label(self.frame_perfil, text="Correo TEC:").grid(row=1, column=0, sticky="w")
        tk.Label(self.frame_perfil, text="Nombre Tutor: (Apellido1 Apellido2 Nombre)").grid(row=3, column=0, sticky="w")
        
        self.entry_user = tk.Entry(self.frame_perfil, width=30)
        self.entry_nombre = tk.Entry(self.frame_perfil  , width=30)
        
        self.entry_user.grid(row=1, column=1)
        self.entry_nombre.grid(row=3, column=1)

        # ----- Botones -----
        tk.Button(self.frame_perfil , text="Cargar Lista", command=self.cargar_lista)\
            .grid(row=5, column=0, pady=10)
        tk.Button(self.frame_perfil , text="Guardar", command=self.perfil.destroy)\
            .grid(row=5, column=1, pady=10)
      


    
    # -----------------------------------------------------------
    def cargar_lista(self):
        ruta = filedialog.askopenfilename(
            filetypes=[("Texto", "*.txt"), ("CSV", "*.csv")]
        )
        if not ruta:
            return
        
        with open(ruta, "r", encoding="utf-8") as f:
            nombres = [line.strip() for line in f.readlines() if line.strip()]

        for widget in self.lista_frame.winfo_children():
            widget.destroy()

        self.check_vars = []
        self.student_checks = []

        tk.Label(self.lista_frame, text="Seleccione quienes asistieron:",
                 font=("Arial", 12, "bold")).pack()

        for nombre in nombres:
            var = tk.BooleanVar()
            chk = tk.Checkbutton(self.lista_frame, text=nombre, variable=var)
            chk.pack(anchor="w")

            self.check_vars.append(var)
            self.student_checks.append(nombre)

    # -----------------------------------------------------------
    def registrar(self):
        usuario = self.entry_user.get().strip()
        contrasena = self.entry_pass.get().strip()
        nombre_tutor = self.entry_nombre.get().strip()
        fecha_tutoria = self.entry_fecha.get().strip()

        # Validaciones
        if not usuario or not contrasena:
            messagebox.showwarning("Faltan datos", "Debe ingresar usuario y contraseña.")
            return

        if not nombre_tutor:
            messagebox.showwarning("Faltan datos", "Debe ingresar el nombre de la tutoría.")
            return

        if not fecha_tutoria:
            messagebox.showwarning("Faltan datos", "Debe ingresar la fecha de la tutoría.")
            return

        lista_asistencia = [
            nombre for nombre, var in zip(self.student_checks, self.check_vars) if var.get()
        ]

        if not lista_asistencia:
            messagebox.showwarning("Sin Asistentes", "Debe seleccionar al menos un estudiante.")
            return

        messagebox.showinfo("Iniciando", "El bot comenzará ahora...")
        run_bot(
            usuario,
            contrasena,
            lista_asistencia,
            nombre_tutor,
            fecha_tutoria
        )




root = tk.Tk()
app = App(root)
root.mainloop()


