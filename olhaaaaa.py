import flet as ft

# Usuário e senha fictícios para teste
USUARIO_CORRETO = "admin"
SENHA_CORRETA = "1234"

def main(page: ft.Page):
    page.title = "Login"
    page.theme_mode = "dark"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Mensagem de erro
    erro_texto = ft.Text("", color=ft.Colors.RED_300)

    # Campos de entrada
    campo_usuario = ft.TextField(
        label="Usuário",
        border_color=ft.Colors.WHITE,
        label_style=ft.TextStyle(color=ft.Colors.WHITE),
        bgcolor=ft.Colors.BLACK,
    )

    campo_senha = ft.TextField(
        label="Senha",
        password=True,
        can_reveal_password=True,
        
        border_color=ft.Colors.WHITE,
        label_style=ft.TextStyle(color=ft.Colors.WHITE),
        bgcolor=ft.Colors.BLACK
    )

    # Função de login
    def fazer_login(e):
        if campo_usuario.value == USUARIO_CORRETO and campo_senha.value == SENHA_CORRETA:
            page.clean()
            page.add(
                ft.Text(
                    f"Bem-vindo, {campo_usuario.value}!",
                    size=30,
                    color=ft.Colors.WHITE,
                    weight=ft.FontWeight.BOLD
                )
            )
        else:
            erro_texto.value = "Usuário ou senha inválidos."
            page.update()

    # Botão de login
    botao_login = ft.ElevatedButton(
        "Entrar",
        on_click=fazer_login,
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.WHITE,
            color=ft.Colors.BLACK,
        )
    )

    # Adiciona os elementos na página
    page.add(
        ft.Column(
            [
                ft.Text("Área de Login", size=28, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                campo_usuario,
                campo_senha,
                botao_login,
                erro_texto
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            width=300,
        )
    )

ft.app(target=main)
