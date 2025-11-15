import tkinter as tk
from tkinter import filedialog, messagebox
from playwright.sync_api import sync_playwright

# ---------------------------
# BOT 
# ---------------------------

def select_choices(page, select_id, texto):
    wrapper = page.locator(
        f"#{select_id}"
    ).locator("xpath=ancestor::div[contains(@class,'choices')]")

    wrapper.locator(".choices__inner").click()

    dropdown = wrapper.locator(".choices__list--dropdown")
    dropdown.wait_for(state="visible")

    opcion = dropdown.locator(f'.choices__item--choice:has-text("{texto}")')
    opcion.wait_for(state="visible")
    opcion.click()




def run_bot(usuario, contrasena, lista_asistencia, nombre_tutor, fecha_tutoria):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://aplics.tec.ac.cr/TutoriasDOPEstudiantes/Login/Index")

        page.fill("#user", usuario)
        page.fill("#pass", contrasena)
        page.click("#ingresar")

        page.wait_for_load_state("networkidle")

        page.locator('a:has-text("Seguimiento")').click()
        page.locator('a[href="/TutoriasDOPEstudiantes/registrotutoria/index"]').click()

        page.wait_for_selector("#ddlPeriodo")

        select_choices(page, "ddlPeriodo", "2 S 2025")
        page.wait_for_load_state("networkidle")

        select_choices(page, "ddlSede", "CA - CAMPUS TECNOLOGICO CENTRAL CARTAGO")
        select_choices(page, "ddlDepartamento", "E - ESCUELA DE INGENIERIA EN ELECTRONICA")
        select_choices(page, "ddlCurso", "EL2114 - CIRCUITOS ELECTRICOS EN CORRIENTE ALTERNA")
        select_choices(page, "ddlTutor", f"{nombre_tutor}")
        select_choices(page, "ddlTipoTutoria", "Tutoría grupal")

        page.fill("#dtpFechaTutoria", f"{fecha_tutoria}")

        page.click("#btnCrearTutoria")
        page.wait_for_timeout(900)

        page.click("#btnConfirmar")
        page.wait_for_timeout(900)

        page.click("button:has-text('Cerrar')")

        page.click("#btnRegistrarAsistencia")
        page.wait_for_selector("#ddlEstudiante")

        # REGISTRAR SOLO LOS QUE ASISTIERON
        for nombre in lista_asistencia:
            select_choices(page, "ddlEstudiante", nombre)
            page.click("#btnGuardarAsistencia")
            page.wait_for_timeout(800)
            page.click("button:has-text('Cerrar')")

        input("Bot terminado. ENTER para cerrar")


# ---------------------------
# INTERFAZ GRAFICA 
# ---------------------------

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Registro de Tutorías - TEC")

        self.frame = tk.Frame(root, padx=15, pady=15)
        self.frame.pack()

        # ----- Campos básicos -----
        tk.Label(self.frame, text="Usuario TEC:").grid(row=0, column=0, sticky="w")
        tk.Label(self.frame, text="Contraseña:").grid(row=1, column=0, sticky="w")
        tk.Label(self.frame, text="Nombre Tutor: (Apellido1 Apellido2 Nombre)").grid(row=2, column=0, sticky="w")
        tk.Label(self.frame, text="Fecha (YYYY-MM-DD):").grid(row=3, column=0, sticky="w")

        self.entry_user = tk.Entry(self.frame, width=30)
        self.entry_pass = tk.Entry(self.frame, width=30, show="*")
        self.entry_nombre = tk.Entry(self.frame, width=30)
        self.entry_fecha = tk.Entry(self.frame, width=30)

        self.entry_user.grid(row=0, column=1)
        self.entry_pass.grid(row=1, column=1)
        self.entry_nombre.grid(row=2, column=1)
        self.entry_fecha.grid(row=3, column=1)

        # ----- Botones -----
        tk.Button(self.frame, text="Cargar Lista", command=self.cargar_lista)\
            .grid(row=4, column=0, pady=10)
        tk.Button(self.frame, text="Registrar Asistencia", command=self.registrar)\
            .grid(row=4, column=1)

        # ----- Lista -----
        self.lista_frame = tk.Frame(self.root)
        self.lista_frame.pack(pady=10)

        self.check_vars = []
        self.student_checks = []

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


