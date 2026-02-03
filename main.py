import flet as ft 


def main_page(page: ft.Page):
    page.title = 'Мое первое приложение!'
    page.theme_mode = ft.ThemeMode.LIGHT

    text_hello = ft.Text('Hello world')

    def on_button_click(_):
        name = name_input.value

        if name:
            text_hello.color = None
            text_hello.value = f'Hello {name}'
            name_input.value = None
        else:
            # name_input.label = 'Введите корректное имя!'
            text_hello.value = 'Введите корректное имя!'
            text_hello.color = ft.Colors.RED


    elevated_button = ft.ElevatedButton('send', icon=ft.Icons.SEND, 
                                        color=ft.Colors.GREEN, icon_color=ft.Colors.ORANGE, 
                                        on_click=on_button_click)

    elevated_button.icon = ft.Icons.ADD

    name_input = ft.TextField(label='Введите имя', on_submit=on_button_click, expand=True)


    def theme_change(_):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK


    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6, on_click=theme_change)

    main_buttons = ft.Row([name_input, elevated_button, theme_button])

    page.add(text_hello, main_buttons)


ft.run(main_page, view=ft.AppView.WEB_BROWSER)