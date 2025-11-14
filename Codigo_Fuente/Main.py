from playwright.sync_api import sync_playwright


def select_choices(page, select_id, texto):
    wrapper = page.locator(f"#{select_id}").locator("xpath=ancestor::div[contains(@class,'choices')]")

    # 1. Abrir dropdown
    wrapper.locator(".choices__inner").click()

    # 2. Esperar dropdown visible
    page.wait_for_selector(".choices__list--dropdown .choices__item--choice", state="visible")

    # 3. Hacer clic en opción por texto
    page.locator(f'.choices__item--choice:has-text("{texto}")').click()



def run_bot(usuario, contrasena):
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        page = browser.new_page()

        page.goto("https://aplics.tec.ac.cr/TutoriasDOPEstudiantes/Login/Index")

        page.fill("#user", usuario)
        page.fill("#pass", contrasena)
        page.click("#ingresar")

        page.wait_for_load_state("networkidle")

        page.locator('a:has-text("Seguimiento")').click()

        page.locator('a[href="/TutoriasDOPEstudiantes/registrotutoria/index"]').click()

        page.wait_for_selector("#ddlPeriodo")


        # Selecciones:
        select_choices(page, "ddlSede", "CA - CAMPUS TECNOLOGICO CENTRAL CARTAGO")
        select_choices(page, "ddlPeriodo", "2 S 2025")
        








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
