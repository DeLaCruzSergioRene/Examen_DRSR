import flet as ft

def main(page: ft.Page):
    page.title = "Examen Final - Registro de Participantes"
    page.padding = 20
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER 

    titulo = ft.Text(
        value="Registro de Participantes", 
        size=30, 
        weight="bold", 
        text_align=ft.TextAlign.CENTER
    )

    nombre = ft.TextField(label="Nombre completo")
    correo = ft.TextField(label="Correo electrónico")

    talleres = ft.Dropdown(
        label="Taller de interés",
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas")
        ]
    )

    lbl_pago = ft.Text("Modalidad de pago:", weight="bold")
    pagos = ft.RadioGroup(
        content=ft.Row([
            ft.Radio(value="Pago completo", label="Pago completo"),
            ft.Radio(value="Pago por cuotas", label="Pago por cuotas"),
        ]),
        value="Pago completo" 
    )

    check_laptop = ft.Checkbox(
        label="Requiere computadora portátil",
        value=False
    )

    lbl_nivel = ft.Text("Nivel: 1")
    def slider_changed(e):
        lbl_nivel.value = f"Nivel: {int(experiencia.value)}"
        page.update()

    experiencia = ft.Slider(
        min=1, max=5, divisions=4, 
        value=1, on_change=slider_changed
    )

    resumen = ft.Text(value="", size=16, color=ft.Colors.BLUE_900)

    def mostrar_resumen(e):
        laptop_status = "Sí" if check_laptop.value else "No"
        
        resumen.value = (
            f"Nombre: {nombre.value}\n"
            f"Correo: {correo.value}\n"
            f"Taller: {talleres.value}\n"
            f"Pago: {pagos.value}\n"
            f"Laptop: {laptop_status}\n"
            f"Nivel: {int(experiencia.value)}"
        )
        page.update()

    boton_resumen = ft.ElevatedButton(
        content=ft.Text("Mostrar resumen"),
        on_click=mostrar_resumen,
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.GREEN_400,
            color=ft.Colors.WHITE
        )
    )

    page.add(
        ft.Column(
            controls=[
                ft.Row([titulo], alignment=ft.MainAxisAlignment.CENTER),
                nombre,
                correo,
                talleres,
                lbl_pago,
                pagos,
                check_laptop,
                ft.Text("Nivel de experiencia:"),
                experiencia,
                lbl_nivel,
                ft.Row([boton_resumen], alignment=ft.MainAxisAlignment.CENTER),
                resumen
            ],
            spacing=15,
            width=500
        )
    )
ft.app(target=main)