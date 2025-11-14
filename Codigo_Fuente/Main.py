from playwright.sync_api import sync_playwright

def run_bot(usuario, contrasena):
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        page = browser.new_page()

        # 1. Entrar al login
        page.goto("https://aplics.tec.ac.cr/TutoriasDOPEstudiantes/Login/Index")

        # 2. Iniciar sesión
        page.fill("#user", usuario)
        page.fill("#pass", contrasena)
        page.click("#ingresar")

        page.wait_for_load_state("networkidle")

# Asegurarse de que la página terminó de cargar
        page.wait_for_load_state("networkidle")

# 1) Forzar que el menú esté visible: click o hover al link "Seguimiento"
        page.locator('a:has-text("Seguimiento")').click()

# 2) Esperar a que aparezca la opción "Registro"
        page.wait_for_selector('a[href="/TutoriasDOPEstudiantes/registrotutoria/index"]', timeout=5000)

# 3) Click en el enlace
        page.locator('a[href="/TutoriasDOPEstudiantes/registrotutoria/index"]').click()

# 4) esperar a al formulario:

        page.wait_for_selector("#ddlSede", timeout=8000)

#         # 4. Llenar formulario
#         page.select_option("#periodo", value="2025-1")
#         page.select_option("#departamento", value="ELECTRONICA")
#         page.select_option("#curso", value="CE4301")
#         page.select_option("#tipo_tutoria", value="GRUPAL")
#         page.select_option("#semana", value="Semana 6")
#         page.fill("#fecha", "2025-03-09")
#         page.select_option("#numero_tutoria", value="1")

#         # 5. Guardar la boleta
#         page.click("text=Crear")
#         page.wait_for_timeout(1000)

#         # 6. Registrar estudiantes uno por uno
#         for est in estudiantes:
#             page.fill("#campoBuscarEstudiante", est)
#             page.wait_for_timeout(500)
#             page.click("text=Agregar")  
#             page.wait_for_timeout(300)

#         # 7. Finalizar
#         page.click("text=Registrar")
#         page.wait_for_timeout(2000)

#         browser.close()


# # Ejemplo de lista de estudiantes
# lista = [
#     "Juan Pérez",
#     "María Castillo",
#     "Luis Martínez",
#     "Ana Gómez"
# ]

run_bot("j.campos@estudiantec.cr", "Fbjsc2121-")
