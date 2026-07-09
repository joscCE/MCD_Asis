import tkinter as tk
from tkinter import filedialog, messagebox, ttk
# Asumimos que run_bot está definido en otro lugar
# from Bot import run_bot
from datetime import datetime, timedelta
import os

# --- Mock de run_bot para pruebas (eliminar si tienes el original) ---
def run_bot(usuario, contrasena, lista_asistencia, nombre_tutor, fecha_tutoria, periodo):
    print("Iniciando Bot mockeado...")
    print(f"Usuario: {usuario}")
    print(f"Asistentes: {lista_asistencia}")
# ---------------------------------------------------------------------

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Registro de Tutorías - TEC")
        self.root.geometry("500x300") # Un tamaño inicial razonable

        # Aplicar un tema de TTK para mejor aspecto visual
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.main_frame = ttk.Frame(root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Variables lógicas (originales)
        self.perfil = None
        self.Nombre_Tutor = None
        self.Correo_Tutor = None
        self.PT = None
        self.semestre = tk.StringVar(value="")

        # --- Fila superior: Perfil y Título ---
        header_frame = ttk.Frame(self.main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))

        ttk.Button(header_frame, text="⚙️ Configurar Perfil", command=self.cargar_perfil)\
            .pack(side=tk.LEFT)

        # --- Bloque 1: Datos de la Tutoría ---
        tuto_frame = ttk.LabelFrame(self.main_frame, text=" Datos de la Tutoría ", padding="15")
        tuto_frame.pack(fill=tk.X, pady=(0, 20))

        # Rejilla para los campos de datos
        tuto_frame.columnconfigure(1, weight=1)

        # Tutoría
        ttk.Label(tuto_frame, text="Tutoría:").grid(row=0, column=0, sticky="w", pady=5, padx=(0, 10))
        self.tutorias = [f"Tutoría {n+1}" for n in range(16)]
        self.tutos = ttk.Combobox(tuto_frame, values=self.tutorias, state="readonly")
        self.tutos.current(0)
        self.tutos.grid(row=0, column=1, sticky="ew", pady=5)
        self.tutos.bind("<<ComboboxSelected>>", self.Actualizar_fecha)

        # Fecha
        ttk.Label(tuto_frame, text="Fecha (YYYY-MM-DD):").grid(row=1, column=0, sticky="w", pady=5, padx=(0, 10))
        self.entry_fecha = ttk.Entry(tuto_frame)
        self.entry_fecha.grid(row=1, column=1, sticky="ew", pady=5)

        # Contraseña
        ttk.Label(tuto_frame, text="Contraseña:").grid(row=2, column=0, sticky="w", pady=5, padx=(0, 10))
        self.contra = ttk.Entry(tuto_frame, show='*')
        self.contra.grid(row=2, column=1, sticky="ew", pady=5)

        # --- Bloque 2: Lista de Integrantes con BUSCADOR ---
        lista_frame_parent = ttk.LabelFrame(self.main_frame, text=" Asistencia de Estudiantes ", padding="15")
        lista_frame_parent.pack(fill=tk.BOTH, expand=True, pady=(0, 20))

        # 1. Campo de búsqueda (NUEVO)
        search_frame = ttk.Frame(lista_frame_parent)
        search_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(search_frame, text="Buscar:").pack(side=tk.LEFT, padx=(0, 5))
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", self.filtrar_lista) # Llama a filtrar al escribir
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Botón para limpiar búsqueda
        ttk.Button(search_frame, text="❌", width=3, command=lambda: self.search_var.set(''))\
            .pack(side=tk.LEFT, padx=(5, 0))

        # 2. Área de lista con Scrollbar (como la versión anterior)
        container_lista = ttk.Frame(lista_frame_parent)
        container_lista.pack(fill=tk.BOTH, expand=True)

        self.canvas_lista = tk.Canvas(container_lista, borderwidth=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container_lista, orient="vertical", command=self.canvas_lista.yview)
        self.scrollable_frame = ttk.Frame(self.canvas_lista)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas_lista.configure(scrollregion=self.canvas_lista.bbox("all"))
        )

        self.canvas_window = self.canvas_lista.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas_lista.configure(yscrollcommand=scrollbar.set)

        # Asegurar que el frame interior tenga el mismo ancho que el canvas para el empaquetado
        def configure_canvas(event):
             self.canvas_lista.itemconfig(self.canvas_window, width=event.width)
        self.canvas_lista.bind("<Configure>", configure_canvas)

        self.canvas_lista.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Variables originales para la asistencia
        self.check_vars = []  # Lista de BooleanVars
        self.student_checks = [] # Lista de nombres (strings)
        self.student_widgets = [] # Lista de tuplas (nombre, widget_chk) para filtrar

        # --- Cargar datos iniciales (originales) ---
        # Se asegura de que la carpeta Datos exista
        if not os.path.exists("Datos"): os.makedirs("Datos")
        self.cargar_lista()
        self.entry_fecha.insert(0,self.Obtener_fecha())
        self.Actualizar_Datos()

        # --- Fila inferior: Botón Registrar ---
        ttk.Button(self.main_frame, text="REGISTRAR ASISTENCIA", style="Accent.TButton", command=self.registrar)\
            .pack(fill=tk.X, ipady=5)

        # Estilo para el botón principal
        self.style.configure("Accent.TButton", font=("Arial", 11, "bold"))

    # --- Lógica de filtrado (NUEVO) ---
    def filtrar_lista(self, *args):
        termino_busqueda = self.search_var.get().lower().strip()

        # Iterar sobre las tuplas (nombre, widget_chk) almacenadas
        for nombre, chk_widget in self.student_widgets:
            if termino_busqueda in nombre.lower():
                # Mostrar si coincide
                chk_widget.pack(anchor="w", pady=2, fill=tk.X)
            else:
                # Ocultar si no coincide
                chk_widget.pack_forget()

        # Reiniciar el scrollview al principio después de filtrar
        self.canvas_lista.yview_moveto(0)

    # --- Lógica Original Modificada para soportar filtrado ---
    def cargar_lista(self):
        # Limpiar widgets previos del frame deslizable
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        self.check_vars = []
        self.student_checks = []
        self.student_widgets = [] # Reiniciar lista de widgets para filtrado

        try:
            with open("Lista_Integrantes", "r", encoding="utf-8") as f:
                nombres = [line.strip() for line in f.readlines() if line.strip()]

            # Si la lista está vacía, mostrar mensaje
            if not nombres:
                ttk.Label(self.scrollable_frame, text="Lista vacía. Cargue integrantes en Perfil.", foreground="gray").pack(pady=20)
                return

            for nombre in nombres:
                var = tk.BooleanVar()
                # Usar el scrollable_frame para los checks
                chk = ttk.Checkbutton(self.scrollable_frame, text=nombre, variable=var)
                chk.pack(anchor="w", pady=2, fill=tk.X) # Importante: fill=tk.X para buen aspecto

                self.check_vars.append(var)
                self.student_checks.append(nombre)
                self.student_widgets.append((nombre, chk)) # Guardar para filtrar después

            # Asegurar que la barra de búsqueda esté limpia al recargar
            self.search_var.set('')

        except FileNotFoundError:
            ttk.Label(self.scrollable_frame, text="No hay lista cargada.\nVe a Perfil > Cargar Lista.", justify=tk.CENTER, foreground="red").pack(pady=20)
            print("No hay lista Cargada")

    # --- Funciones Originales (Intactas en lógica) ---
    def Actualizar_Datos(self):
        try:
            Datos = self.Obtener_Datos_Perfil()
            self.Nombre_Tutor = Datos[1] # correo del tutor (según tu comentario original)
            self.Correo_Tutor = Datos[0] # nombre del tutor
            self.PT = Datos[2]
            # Pequeña corrección para evitar error si Datos[3] no existe o es corto
            if len(Datos) > 3:
                self.semestre = tk.StringVar(value=(str(Datos[3]))[:3])
            else:
                self.semestre = tk.StringVar(value="")
        except Exception as e:
            print(f"hubo un error al actualizar datos: {e}")

    def Actualizar_fecha(self, event):
        if not self.PT: return
        num_tutoria = self.tutos.current()
        try:
            tuto1 = datetime.strptime(str(self.PT), "%Y-%m-%d").date()
            fecha_tutoria_n = tuto1 + timedelta(days= 7*(num_tutoria))
            self.entry_fecha.delete(0,tk.END)
            self.entry_fecha.insert(0,str(fecha_tutoria_n))
        except ValueError:
            print("Formato de fecha de primera tutoría incorrecto en perfil.")

    # --- Pestaña de perfil ---
    def cargar_perfil(self):
        self.perfil = tk.Toplevel(self.root)
        self.perfil.title("Perfil de Tutor")
        self.perfil.geometry("450x450")

        frame_perfil_parent = ttk.Frame(self.perfil, padding="20")
        frame_perfil_parent.pack(fill=tk.BOTH, expand=True)

        self.frame_perfil = ttk.LabelFrame(frame_perfil_parent, text=" Datos del Tutor ", padding="15")
        self.frame_perfil.pack(fill=tk.BOTH, expand=True)

        # Rejilla para el perfil
        self.frame_perfil.columnconfigure(1, weight=1)

        # ----- Campos básicos -----
        ttk.Label(self.frame_perfil, text="Correo TEC:").grid(row=0, column=0, sticky="w", pady=5, padx=(0, 10))
        self.entry_user = ttk.Entry(self.frame_perfil)
        self.entry_user.grid(row=0, column=1, sticky="ew", pady=5)

        ttk.Label(self.frame_perfil, text="Nombre Tutor:\n(Apellido1 Apellido2 Nombre)").grid(row=1, column=0, sticky="w", pady=5, padx=(0, 10))
        self.entry_nombre = ttk.Entry(self.frame_perfil)
        self.entry_nombre.grid(row=1, column=1, sticky="ew", pady=5)

        ttk.Label(self.frame_perfil, text="Fecha primera tuto\n(YYYY-MM-DD):").grid(row=2, column=0, sticky="w", pady=5, padx=(0, 10))
        self.entry_PT = ttk.Entry(self.frame_perfil)
        self.entry_PT.grid(row=2, column=1, sticky="w", pady=5)

        # Semestre con Checkbuttons de TTK
        ttk.Label(self.frame_perfil, text="Semestre:").grid(row=3, column=0, sticky="w", pady=10)
        sem_frame = ttk.Frame(self.frame_perfil)
        sem_frame.grid(row=3, column=1, sticky="w", pady=10)

        self.sem1 = ttk.Checkbutton(sem_frame, text="Sem 1", variable=self.semestre, onvalue="1 S", offvalue="")
        self.sem1.pack(side=tk.LEFT, padx=(0, 10))

        self.sem2 = ttk.Checkbutton(sem_frame, text="Sem 2", variable=self.semestre, onvalue="2 S", offvalue="")
        self.sem2.pack(side=tk.LEFT)

        # Rellenar campos existentes (Lógica original)
        self.entry_user.insert(0, str(self.Correo_Tutor if self.Correo_Tutor else ""))
        self.entry_nombre.insert(0, str(self.Nombre_Tutor if self.Nombre_Tutor else ""))
        self.entry_PT.insert(0, str(self.PT if self.PT else ""))

        # Separador visual
        ttk.Separator(frame_perfil_parent, orient="horizontal").pack(fill=tk.X, pady=15)

        # ----- Botones -----
        btn_frame = ttk.Frame(frame_perfil_parent)
        btn_frame.pack(fill=tk.X)

        ttk.Button(btn_frame, text="Cargar Archivo Lista", command=self.Elegir_Lista)\
            .pack(side=tk.LEFT)

        ttk.Button(btn_frame, text="Guardar Cambios",
                   command= lambda:[self.Obtener_Enviar_Datos([self.entry_user,self.entry_nombre, self.entry_PT, self.semestre]),
                                    self.cargar_lista(),
                                    self.Actualizar_Datos()])\
            .pack(side=tk.RIGHT)

    # --- Funciones de guardado y carga de archivos (Intactas) ---
    def Obtener_Enviar_Datos(self, Entries):
        Datos = []
        for n in Entries:
            if isinstance(n, tk.StringVar):
                Datos.append(n.get() + " " + self.entry_PT.get()[:4])
                continue
            Datos.append(n.get())
        self.guardar_datos(Datos)

    def guardar_datos(self, Datos):
        with open("Datos/Datos_No_tocar", "w", encoding="utf-8") as file:
            for dato in Datos:
                file.write(str(dato)+'\n')
        self.perfil.destroy()

    def Elegir_Lista(self):
        ruta = filedialog.askopenfilename(
            filetypes=[("Texto", "*.txt"), ("CSV", "*.csv")]
        )
        if not ruta:
            return

        with open(ruta, "r", encoding="utf-8") as f:
            nombres = [line.strip() for line in f.readlines() if line.strip()]

        with open("Lista_Integrantes", "w", encoding="utf-8") as l:
            for n in nombres:
                l.write(str(n)+'\n')
        # f y l se cierran automáticamente con 'with'
        self.perfil.lift() # Asegurar que la ventana de perfil siga arriba
        messagebox.showinfo("Éxito", "Lista cargada correctamente.", parent=self.perfil)

    def Obtener_fecha(self):
        return datetime.now().strftime("%Y-%m-%d")

    def Obtener_Anio(self):
        return datetime.now().strftime("%Y")

    def Obtener_Datos_Perfil(self):
        if not os.path.exists("Datos/Datos_No_tocar"): return []
        with open("Datos/Datos_No_tocar", "r", encoding="utf-8") as f:
            Datos = [line.strip() for line in f.readlines() if line.strip()]
        return Datos

    # --- Registrar (Lógica original intacta) ---
    def registrar(self):
        usuario = self.Correo_Tutor
        nombre_tutor = self.Nombre_Tutor
        contrasena = self.contra.get().strip()
        fecha_tutoria = self.entry_fecha.get().strip()

        if not self.PT:
            messagebox.showwarning("Perfil Incompleto", "Por favor, configure el perfil del tutor primero.")
            return

        periodo = f"{self.semestre.get()} {self.PT[:4]}"

        # Validaciones originales
        if not usuario or not contrasena:
            messagebox.showwarning("Faltan datos", "Debe ingresar usuario y contraseña.")
            return

        if not nombre_tutor:
            messagebox.showwarning("Faltan datos", "Debe configurar el nombre del tutor en el perfil.")
            return

        if not fecha_tutoria:
            messagebox.showwarning("Faltan datos", "Debe ingresar la fecha de la tutoría.")
            return

        # Recolectar asistencia (Esta lógica sigue funcionando igual)
        lista_asistencia = [
            nombre for nombre, var in zip(self.student_checks, self.check_vars) if var.get()
        ]

        if not lista_asistencia:
            messagebox.showwarning("Sin Asistentes", "Debe seleccionar al menos un estudiante.")
            return

        messagebox.showinfo("Iniciando Bot", "El bot de asistencia comenzará a ejecutarse ahora...")
        run_bot(
            usuario,
            contrasena,
            lista_asistencia,
            nombre_tutor,
            fecha_tutoria,
            periodo
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()