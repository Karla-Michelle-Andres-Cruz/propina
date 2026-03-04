import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora de Propina"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    txt_monto = ft.TextField(label="Monto de la cuenta", width=250, keyboard_type=ft.KeyboardType.NUMBER)
    
    txt_porcentaje = ft.Text("Propina: 5%")
    txt_propina = ft.Text("Propina calculada: $0.00")
    txt_total = ft.Text("Total a pagar: $0.00")

    def calcular(e):
        if txt_monto.value:
            monto = float(txt_monto.value)
            porcentaje = slider.value

            propina = monto * (porcentaje / 100)
            total = monto + propina

            txt_porcentaje.value = f"Propina: {int(porcentaje)}%"
            txt_propina.value = f"Propina calculada: ${propina:.2f}"
            txt_total.value = f"Total a pagar: ${total:.2f}"

            page.update()

    slider = ft.Slider(
        min=5,
        max=25,
        divisions=7,
        value=5,
        label="{value}%",
        on_change=calcular,
        width=300
    )

    page.add(ft.Text(
        value = "Calculadora de Propina",
        size=24,
        color = ft.Colors.WHITE,
        weight = ft.FontWeight.BOLD,
        italic = False,
        text_align=ft.TextAlign.CENTER,
        max_lines=2,
        overflow=ft.TextOverflow.ELLIPSIS
    ))
    
    page.add(
        ft.Column(
            [
                txt_monto,
                slider,
                txt_porcentaje,
                txt_propina,
                txt_total
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.app(main)