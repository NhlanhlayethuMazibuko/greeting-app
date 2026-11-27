import flet as ft


def main(page: ft.Page):
    page.title = "Greeting App"
    name = ""

    name_field = ft.TextField(label="Your name", width=300)

    def close_dialog(e):
        page.pop_dialog()

    async def continue_click(e):
        nonlocal name
        if not name_field.value or name_field.value.strip() == "":
            dialog = ft.AlertDialog(
                title=ft.Text("Name required"),
                content=ft.Text("Please enter your name before continuing."),
                actions=[ft.TextButton("OK", on_click=close_dialog)],
            )
            page.show_dialog(dialog)
            return
        name = name_field.value.strip()
        await page.push_route("/greeting")

    async def back_click(e):
        await page.push_route("/")

    def route_change():
        page.views.clear()
        page.views.append(
            ft.View(
                route="/",
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                vertical_alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    ft.Text("Welcome to the Greeting App", size=28, weight=ft.FontWeight.BOLD),
                    name_field,
                    ft.Button("Continue", on_click=continue_click),
                ],
            )
        )
        if page.route == "/greeting":
            page.views.append(
                ft.View(
                    route="/greeting",
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    vertical_alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.Text(f"Hello, {name}!", size=32, weight=ft.FontWeight.BOLD),
                        ft.Button("Back", on_click=back_click),
                    ],
                )
            )
        page.update()

    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            top_view = page.views[-1]
            await page.push_route(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    route_change()


ft.run(main)
