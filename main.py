import flet as ft 


def main_page(page: ft.Page):
    page.title = 'Мое первое приложение!'
    page.theme_mode = ft.ThemeMode.LIGHT

    text_hello = ft.Text('Hello world')

    icon_button = ft.IconButton(icon=ft.Icons.SEND)
    text_button = ft.TextButton('send')
    elevated_button = ft.ElevatedButton('send')

    name_input = ft.TextField(label='Введите имя')

    page.add(text_hello, name_input, icon_button, text_button, elevated_button)


ft.run(main_page)