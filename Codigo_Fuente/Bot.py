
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


