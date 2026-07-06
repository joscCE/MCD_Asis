import tkinter as tk
from tkinter import filedialog, messagebox,ttk
from Bot import run_bot
from datetime import datetime
import csv
from datetime import date, timedelta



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
        self.Nombre_Tutor = None
        self.Correo_Tutor = None
        self.PT = None
        self.semestre = tk.StringVar(value="")

        tk.Button(self.frame, text="Perfil", command=self.cargar_perfil)\
            .grid(row=0,column=0, sticky="W")
      
        tk.Button(self.frame , text="Registrar Asistencia", command=self.registrar)\
            .grid(row=6, column=1)


        tk.Label(self.frame, text="Tutoria:").grid(row=2, column=0, sticky="w")

        self.tutorias = []
        for n in range(16):
            self.tutorias.append(f"Tutoria {n+1}")

        self.tutos = ttk.Combobox(self.frame,values=self.tutorias,width= 27, text="Escoge una tutoria")
        self.tutos.current(0)
        self.tutos.grid(row = 2, column= 1)

        
        self.tutos.bind("<<ComboboxSelected>>", self.Actualizar_fecha)      




        tk.Label(self.frame, text="Fecha (YYYY-MM-DD):").grid(row=3, column=0, sticky="w")
        self.entry_fecha = tk.Entry(self.frame, width=30)
        self.entry_fecha.grid(row=3, column=1)

        tk.Label(self.frame, text="Contrasena:").grid(row=4, column=0, sticky="w")
        self.contra = tk.Entry(self.frame, width=30, show='*')
        self.contra.grid(row=4, column=1)


        # ----- Lista -----
        self.lista_frame = tk.Frame(self.root)
        self.lista_frame.pack(pady=10)

        self.check_vars = []
        self.student_checks = []
            
        #-------- Cargar lista de integrantes ----------------------------
        self.cargar_lista()

        #------------Cargar_fecha_de_hoy--------------------------------------

        self.entry_fecha.insert(0,self.Obtener_fecha())
        self.Actualizar_Datos()


    def Actualizar_Datos(self):
        try:
            Datos = self.Obtener_Datos_Perfil()
            self.Nombre_Tutor = Datos[1] #correo del tutor
            self.Correo_Tutor = Datos[0] #nombre del tutor
            self.PT = Datos[2]
            self.semestre = tk.StringVar(value=(str(Datos[3]))[:3])
  
        except:
            print("hubo un error")    


        #------Combox para las tutos (se calculan automaticamente las fechas)------

        
    def Actualizar_fecha(self, event):
        num_tutoria = self.tutos.current() 
        tuto1 = datetime.strptime(str(self.PT), "%Y-%m-%d").date()
        
        fecha_tutoria_n = tuto1 + timedelta(days= 7*(num_tutoria))
        self.entry_fecha.delete(0,tk.END)
        self.entry_fecha.insert(0,str(fecha_tutoria_n))



    # ------------------pestana de perfil-----------------------------------------
    
    def cargar_perfil(self):
        self.perfil = tk.Toplevel(self.root)
        self.perfil.title("perfil de tutor")
        self.frame_perfil = tk.Frame(self.perfil, padx=15, pady=15)
        self.frame_perfil.pack()
             # ----- Campos básicos -----
        tk.Label(self.frame_perfil, text="Correo TEC:").grid(row=1, column=0, sticky="w")
        tk.Label(self.frame_perfil, text="Nombre Tutor: (Apellido1 Apellido2 Nombre)").grid(row=3, column=0, sticky="w")
    
        tk.Label(self.frame_perfil, text="Fecha primera tuto (YYYY-MM-DD)").grid(row=5, column=0, sticky="w")
                

        self.entry_user = tk.Entry(self.frame_perfil, width=30)
        self.entry_nombre = tk.Entry(self.frame_perfil  , width=30)
        
        self.entry_user.grid(row=1, column=1)
        self.entry_nombre.grid(row=3, column=1)



        self.entry_PT = tk.Entry(self.frame_perfil, width=10)
        self.entry_PT.grid(row = 5, column = 1)
        
        
        #insertar semestre y anio 


        

        self.sem1 = tk.Checkbutton(self.frame_perfil, text="Sem 1", variable=self.semestre, onvalue="1 S", offvalue="")
        self.sem1.grid(row=6, column=0)

        self.sem2 = tk.Checkbutton(self.frame_perfil, text="Sem 2", variable=self.semestre, onvalue="2 S", offvalue="")
        self.sem2.grid(row=6, column=1)


        #actualizar los espacios

        self.entry_user.insert(0, str(self.Correo_Tutor))
        self.entry_nombre.insert(0, str(self.Nombre_Tutor))
        self.entry_PT.insert(0, str(self.PT))


        # ----- Botones -----
        tk.Button(self.frame_perfil , text="Cargar Lista", command=self.Elegir_Lista)\
            .grid(row=7, column=0, pady=10)
        tk.Button(self.frame_perfil , text="Guardar", command= lambda:[self.Obtener_Enviar_Datos([self.entry_user,self.entry_nombre, self.entry_PT, self.semestre]), self.cargar_lista(), self.Actualizar_Datos()])\
            .grid(row=7, column=1, pady=10)

        #Cargar Datos desde "Datos No tocar"


    # ---------------------Obtener Datos de los entries --------------------------------------

    def Obtener_Enviar_Datos(self, Entries):
        Datos = []
        for n in Entries:
            if isinstance(n, tk.StringVar):
                Datos.append(n.get() + " " + self.entry_PT.get()[:4])
                continue    
            Datos.append(n.get())
        self.guardar_datos(Datos)

    # ---------------------guardar los datos --------------------------------------

    def guardar_datos(self, Datos):
        with open("Datos/Datos_No_tocar", "w") as file:
            for dato in Datos:
                file.write(str(dato)+'\n')
        self.perfil.destroy()

    # -----------------------------------------------------------
    def cargar_lista(self):
        try:
            with open("Lista_Integrantes", "r", encoding="utf-8") as f:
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
        
        except:
            print("No hay lista Cargada")

    def Elegir_Lista(self):
        ruta = filedialog.askopenfilename(
            filetypes=[("Texto", "*.txt"), ("CSV", "*.csv")]
        )
        if not ruta:
            return
        
        with open(ruta, "r", encoding="utf-8") as f:
            nombres = [line.strip() for line in f.readlines() if line.strip()]
        
        with open("Lista_Integrantes", "w") as l:
            for n in nombres:
                l.write(str(n)+'\n')
        f.close()
        l.close()


    # ---------------Obtener fecha del dia------------------------     


    def Obtener_fecha(self):
        Fecha_hoy = datetime.now().strftime("%Y-%m-%d")
        return Fecha_hoy
    def Obtener_Anio(self):
        Anio = datetime.now().strftime("%Y")
        return Anio


# ---------------Obtener Datos de perfil------------------------     

    def Obtener_Datos_Perfil(self):
        with open("Datos/Datos_No_tocar", "r", encoding="utf-8") as f:
            Datos = [line.strip() for line in f.readlines() if line.strip()]
        return Datos
    
    # -----------------------------------------------------------
    def registrar(self):
        usuario = self.Correo_Tutor
        nombre_tutor = self.Nombre_Tutor
        contrasena = self.contra.get().strip()
        
        fecha_tutoria = self.entry_fecha.get().strip()

        periodo = f"{self.semestre.get()} {self.PT[:4]}"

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
            fecha_tutoria,
            periodo
        )




root = tk.Tk()
app = App(root)
root.mainloop()


