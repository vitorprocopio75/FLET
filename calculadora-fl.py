import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora"
    page.window_width = 300
    page.window_height = 450
    page.window_resizable = False

    expressao = ft.Text(value="", size=32)

    def atualizar_expressao(valor):
        expressao.value += valor
        page.update()

    def limpar(e):
        expressao.value = ""
        page.update()

    def calcular(e):
        try:
            resultado = str(eval(expressao.value.replace("×", "*").replace("÷", "/")))
            expressao.value = resultado
        except:
            expressao.value = "Erro"
        page.update()

    botoes = [
        ["7", "8", "9", "÷"],
        ["4", "5", "6", "×"],
        ["1", "2", "3", "-"],
        ["0", "C", "=", "+"]
    ]

    layout_botoes = []

    for linha in botoes:
        row = []
        for item in linha:
            if item == "C":
                btn = ft.ElevatedButton(text=item, on_click=limpar)
            elif item == "=":
                btn = ft.ElevatedButton(text=item, on_click=calcular)
            else:
                btn = ft.ElevatedButton(text=item, on_click=lambda e, v=item: atualizar_expressao(v))
            row.append(btn)
        layout_botoes.append(ft.Row(row, alignment=ft.MainAxisAlignment.SPACE_EVENLY))

    page.add(
        ft.Container(
            content=expressao,
            alignment=ft.alignment.center_right,
            padding=20,
            bgcolor=ft.Colors.WHITE,
            width=300,
            height=80
        ),
        ft.Column(layout_botoes, alignment=ft.MainAxisAlignment.CENTER, spacing=10)
    )

ft.app(target=main)
