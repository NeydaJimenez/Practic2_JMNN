import flet as ft


def main(page: ft.Page):
    page.title = "Registro de Eventos"
    page.bgcolor = ft.Colors.GREY_100
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # ---------- TÍTULO ----------
    titulo = ft.Text(
        "Formulario de Registro de Evento",
        size=26,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.GREY_800,
        text_align=ft.TextAlign.CENTER
    )

    subtitulo = ft.Text(
        "Complete la información solicitada",
        size=14,
        color=ft.Colors.GREY_600,
        text_align=ft.TextAlign.CENTER
    )

    # ---------- CAMPOS ----------
    nombre_evento = ft.TextField(
        label="Nombre del evento",
        hint_text="Ej: Congreso Empresarial 2026",
        width=450
    )

    tipo_evento = ft.Dropdown(
        label="Tipo de evento",
        width=450,
        options=[
            ft.dropdown.Option("Conferencia"),
            ft.dropdown.Option("Taller"),
            ft.dropdown.Option("Reunión"),
        ],
        value="Conferencia"
    )

    modalidad = ft.RadioGroup(
        value="Presencial",
        content=ft.Row(
            [
                ft.Radio(value="Presencial", label="Presencial"),
                ft.Radio(value="Virtual", label="Virtual"),
            ],
            alignment=ft.MainAxisAlignment.CENTER
        ),
    )

    requiere_inscripcion = ft.Checkbox(
        label="Requiere inscripción previa",
        value=False
    )

    duracion = ft.Slider(
        min=1,
        max=8,
        divisions=7,
        label="{value} horas",
        value=1,
        width=450
    )

    # ---------- FECHA ----------
    fecha_texto = ft.Text("Fecha no seleccionada", color=ft.Colors.GREY_700)

    def on_date_change(e):
        if e.control.value:
            fecha_texto.value = f"Fecha: {e.control.value.strftime('%d/%m/%Y')}"
            page.update()

    date_picker = ft.DatePicker(on_change=on_date_change)
    page.overlay.append(date_picker)

    def abrir_fecha(e):
        date_picker.open = True
        page.update()

    boton_fecha = ft.ElevatedButton(
        "Seleccionar fecha",
        on_click=abrir_fecha,
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.PINK_100,
            color=ft.Colors.GREY_900
        )
    )

    # ---------- RESUMEN ----------
    resumen = ft.Text(
        "",
        size=15,
        weight=ft.FontWeight.W_500,
        text_align=ft.TextAlign.CENTER
    )

    def mostrar_resumen(e):
        if not nombre_evento.value:
            resumen.value = "Debe ingresar un nombre de evento."
            resumen.color = ft.Colors.RED_400
        else:
            resumen.value = (
                f"Evento: {nombre_evento.value}\n"
                f"Tipo: {tipo_evento.value}\n"
                f"Modalidad: {modalidad.value}\n"
                f"Inscripción previa: {'Sí' if requiere_inscripcion.value else 'No'}\n"
                f"Duración: {int(duracion.value)} horas\n"
                f"{fecha_texto.value}"
            )
            resumen.color = ft.Colors.GREY_800

        page.update()

    boton_resumen = ft.ElevatedButton(
        "Mostrar resumen",
        on_click=mostrar_resumen,
        width=220,
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.PINK_200,
            color=ft.Colors.BLACK,
            shape=ft.RoundedRectangleBorder(radius=8)
        )
    )

    # ---------- TARJETA CONTENEDORA ----------
    tarjeta = ft.Container(
        content=ft.Column(
            [
                titulo,
                subtitulo,
                ft.Divider(),
                nombre_evento,
                tipo_evento,
                ft.Text("Modalidad:", weight=ft.FontWeight.BOLD),
                modalidad,
                requiere_inscripcion,
                ft.Text("Duración estimada (horas):", weight=ft.FontWeight.BOLD),
                duracion,
                ft.Row(
                    [boton_fecha, fecha_texto],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                boton_resumen,
                ft.Divider(),
                resumen
            ],
            spacing=18,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        width=520,
        padding=30,
        border_radius=12,
        bgcolor=ft.Colors.WHITE,
        shadow=ft.BoxShadow(
            blur_radius=15,
            color=ft.Colors.GREY_400,
            offset=ft.Offset(0, 4)
        )
    )

    page.add(tarjeta)


if __name__ == "__main__":
    ft.run(main)