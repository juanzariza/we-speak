import threading

from .base_screen import BaseScreen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.app import App
import requests


class RecoveryScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(15))

        title = Label(
            text="Recuperar Cuenta",
            font_size=dp(24),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 0.15)
        )

        self.mode_spinner = Spinner(
            text="Recuperar Contraseña",
            values=("Recuperar Contraseña", "Recuperar Contraseña por email", "Recuperar Usuario"),
            size_hint=(1, 0.1),
            font_size=dp(14),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        self.mode_spinner.bind(text=self.on_mode_change)

        self.email_input = TextInput(
            hint_text="Ingresa tu correo electrónico",
            multiline=False,
            size_hint=(1, 0.1),
            font_size=dp(14)
        )

        self.username_input = TextInput(
            hint_text="Nombre de Usuario actual",
            multiline=False,
            size_hint=(1, 0.1),
            font_size=dp(14)
        )

        self.new_password_input = TextInput(
            hint_text="Nueva contraseña",
            password=True,
            multiline=False,
            size_hint=(1, 0.1),
            font_size=dp(14)
        )

        self.message_label = Label(
            text="",
            color=(0, 0, 0, 1),
            size_hint=(1, 0.1),
            font_size=dp(13)
        )

        self.recover_btn = Button(
            text="CONFIRMAR",
            font_size=dp(16),
            size_hint=(1, 0.1),
            background_color=(0.6, 0.95, 0.65, 1),
            color=(1, 1, 1, 1)
        )
        self.recover_btn.bind(on_press=self.do_recover)

        back_btn = Button(
            text="VOLVER AL LOGIN",
            font_size=dp(14),
            size_hint=(1, 0.1),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())

        layout.add_widget(title)
        layout.add_widget(self.mode_spinner)
        layout.add_widget(self.email_input)
        layout.add_widget(self.username_input)
        layout.add_widget(self.new_password_input)
        layout.add_widget(self.message_label)
        layout.add_widget(self.recover_btn)
        layout.add_widget(back_btn)

        self.add_widget(layout)

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def on_enter(self, *args):
        """Resetea el formulario cada vez que se muestra la pantalla."""
        self.email_input.text = ""
        self.username_input.text = ""
        self.new_password_input.text = ""
        self.message_label.text = ""
        self.mode_spinner.text = "Recuperar Contraseña"
        self.on_mode_change(self.mode_spinner, "Recuperar Contraseña")

    # ------------------------------------------------------------------
    # Mode selector
    # ------------------------------------------------------------------

    def on_mode_change(self, spinner, text):
        if text == "Recuperar Usuario":
            self.username_input.disabled = True
            self.username_input.opacity = 0
            self.new_password_input.disabled = True
            self.new_password_input.opacity = 0
        elif text == "Recuperar Contraseña por email":
            self.username_input.disabled = True
            self.username_input.opacity = 0
            self.new_password_input.disabled = False
            self.new_password_input.opacity = 1
        else:  # "Recuperar Contraseña"
            self.username_input.disabled = False
            self.username_input.opacity = 1
            self.new_password_input.disabled = False
            self.new_password_input.opacity = 1

        self.message_label.text = ""

    # ------------------------------------------------------------------
    # Recovery action — validation on main thread, network on background
    # ------------------------------------------------------------------

    def do_recover(self, instance):
        email = self.email_input.text.strip()
        mode = self.mode_spinner.text

        if not email:
            self.show_message("Por favor, ingresa tu email.", error=True)
            return

        # Validate mode-specific fields before spawning the thread
        username = None
        new_password = None

        if mode == "Recuperar Contraseña":
            username = self.username_input.text.strip()
            new_password = self.new_password_input.text.strip()
            if not username or not new_password:
                self.show_message("Completa todos los campos.", error=True)
                return

        elif mode == "Recuperar Contraseña por email":
            new_password = self.new_password_input.text.strip()
            if not new_password:
                self.show_message("Ingresa la nueva contraseña.", error=True)
                return

        api_url = App.get_running_app().api_url

        # Disable button while request is in flight
        self.recover_btn.disabled = True
        self.show_message("Procesando...", error=False)

        threading.Thread(
            target=self._request_thread,
            args=(mode, email, username, new_password, api_url),
            daemon=True
        ).start()

    def _request_thread(self, mode, email, username, new_password, api_url):
        """Runs in a background thread — never touches widgets directly."""

        def ui(msg, error=False, navigate_back=False):
            def _update(dt):
                self.show_message(msg, error=error)
                self.recover_btn.disabled = False
                if navigate_back:
                    Clock.schedule_once(lambda dt2: self.go_back(), 2)
            Clock.schedule_once(_update, 0)

        try:
            if mode == "Recuperar Usuario":
                r = requests.post(
                    f"{api_url}/recover/username",
                    json={"email": email},
                    timeout=10
                )
                if r.status_code == 200:
                    username_found = r.json().get("username", "")
                    ui(f"Tu usuario es: {username_found}", error=False)
                else:
                    detail = self._safe_detail(r)
                    ui(detail, error=True)

            elif mode == "Recuperar Contraseña por email":
                r = requests.post(
                    f"{api_url}/recover/password/email",
                    json={"email": email, "new_password": new_password},
                    timeout=10
                )
                if r.status_code == 200:
                    ui("¡Contraseña actualizada! Volviendo al login...", error=False, navigate_back=True)
                else:
                    detail = self._safe_detail(r)
                    ui(detail, error=True)

            else:  # Recuperar Contraseña
                r = requests.post(
                    f"{api_url}/recover/password",
                    json={"email": email, "username": username, "new_password": new_password},
                    timeout=10
                )
                if r.status_code == 200:
                    ui("¡Contraseña actualizada! Volviendo al login...", error=False, navigate_back=True)
                else:
                    detail = self._safe_detail(r)
                    ui(detail, error=True)

        except requests.exceptions.ConnectionError:
            ui("No se pudo conectar al servidor.\nVerifica que el backend esté activo.", error=True)
        except requests.exceptions.Timeout:
            ui("Tiempo de espera agotado. Intenta de nuevo.", error=True)
        except Exception as e:
            ui(f"Error inesperado: {str(e)}", error=True)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _safe_detail(response):
        try:
            return response.json().get("detail", f"Error {response.status_code}")
        except Exception:
            return f"Error {response.status_code}"

    def show_message(self, text, error=False):
        self.message_label.text = text
        self.message_label.color = (1, 0.3, 0.3, 1) if error else (0.3, 1, 0.3, 1)

    def go_back(self):
        self.message_label.text = ""
        self.manager.current = "login"
