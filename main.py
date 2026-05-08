import flet as ft
from datetime import datetime

def main_page(page: ft.Page):
    page.title = "Приветствия"
    page.theme_mode = ft.ThemeMode.LIGHT

    # Списки для истории и любимых имен
    greeting_history = []  # будет хранить кортеж: (имя, время)
    favorites = []

    # Текстовые элементы для отображения
    hello_text = ft.Text("Hello world")
    history_text = ft.Text("История приветствий")
    favorites_text = ft.Text("Любимые имена")

    # Поле ввода имени
    name_input = ft.TextField(label="Введите имя")

    # Функция обновления истории на экране
    def update_history(filtered_list=None):
        display_list = filtered_list if filtered_list is not None else greeting_history
        if not display_list:
            history_text.value = "История приветствий"
        else:
            lines = [f"{name} ({time.strftime('%H:%M')})" for name, time in display_list]
            history_text.value = "История приветствий:\n- " + "\n- ".join(lines)
        page.update()

    # Приветствие и добавление в историю
    def on_button_click(e):
        name = name_input.value.strip()
        if not name:
            hello_text.value = "Ошибка: имя пустое!"
            hello_text.color = ft.Colors.RED
            page.update()
            return

        hello_text.value = f"Привет, {name}"
        hello_text.color = None

        now = datetime.now()
        greeting_history.append((name, now))

        # Ограничение до последних 5
        if len(greeting_history) > 5:
            greeting_history.pop(0)

        update_history()
        name_input.value = ""
        page.update()

    send_button = ft.ElevatedButton("SEND", icon=ft.Icons.SEND, on_click=on_button_click)
    name_input.on_submit = on_button_click  # Enter тоже работает

    # Добавление последнего имени в избранное
    def add_to_favorites(e):
        if not greeting_history:
            return
        last_name = greeting_history[-1][0]
        if last_name not in favorites:
            favorites.append(last_name)
            favorites_text.value = "Любимые имена:\n- " + "\n- ".join(favorites)
            page.update()

    favorite_button = ft.ElevatedButton("Добавить в избранное", on_click=add_to_favorites)

    # Очистка истории
    def clear_history(e):
        greeting_history.clear()
        update_history()
        page.update()

    clear_button = ft.IconButton(icon=ft.Icons.CLEAR, on_click=clear_history)

    # Фильтры по времени
    def show_morning(e):
        morning_list = [(name, time) for name, time in greeting_history if time.hour < 12]
        update_history(morning_list)

    def show_evening(e):
        evening_list = [(name, time) for name, time in greeting_history if time.hour >= 12]
        update_history(evening_list)

    morning_button = ft.ElevatedButton("Утренние (до 12:00)", on_click=show_morning)
    evening_button = ft.ElevatedButton("Вечерние (после 12:00)", on_click=show_evening)

    # Добавляем все элементы на страницу
    page.add(
        hello_text,
        name_input,
        send_button,
        favorite_button,
        clear_button,
        morning_button,
        evening_button,
        history_text,
        favorites_text
    )

ft.run(main_page)