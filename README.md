# Greeting App

A two-screen app I built with Flet for the FNB App Academy (Unit 4: Multi-View Apps).

You type your name on the home screen and press Continue. The app takes you to a second
screen that says hello to you by name. There's a Back button to go back to the start.
If you press Continue without typing a name, a popup asks you to enter one first.

## What I practised

- Two views (`/` and `/greeting`) using `ft.View` and `page.on_route_change`
- Moving between screens with `await page.push_route()` in async click handlers
- Keeping the name in a variable inside `main` so both screens can use it
- Showing an `AlertDialog` with `page.show_dialog()`

## How to run it

python -m venv venv
venv\Scripts\activate
pip install flet
flet run

## Screenshots

![Home screen](Home.png)
![Greeting screen](Greeting.png)
