import threading

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.app import App
from .base_screen import BaseScreen
import requests

DOC_TYPES = ("CC", "TI", "CE", "PP", "NIT")
DOC_TYPE_LABELS = {
    "CC": "CC - Cédula Ciudadanía",
    "TI": "TI - Tarjeta Identidad",
    "CE": "CE - Cédula Extranjería",
    "PP": "PP - Pasaporte",
    "NIT": "NIT",
}


class RegisterScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(10))

        title = Label(
            text="Crear Cuenta",
            font_size=dp(26),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 0.1)
        )

        self.fullname_input = TextInput(
            hint_text="Nombre completo",
            multiline=False,
            size_hint=(1, 0.08),
            font_size=dp(14)
        )

        self.username_input = TextInput(
            hint_text="Usuario (nombre de usuario)",
            multiline=False,
            size_hint=(1, 0.08),
            font_size=dp(14)
        )

        self.email_input = TextInput(
            hint_text="Correo electrónico",
            multiline=False,
            size_hint=(1, 0.08),
            font_size=dp(14)
        )

        # Fila documento: tipo + número
        doc_row = BoxLayout(orientation="horizontal", size_hint=(1, 0.08), spacing=dp(8))
        self.doc_tipo_spinner = Spinner(
            text="CC",
            values=DOC_TYPES,
            size_hint=(0.32, 1),
            font_size=dp(13),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        self.doc_numero_input = TextInput(
            hint_text="Número de documento",
            multiline=False,
            size_hint=(0.68, 1),
            font_size=dp(14)
        )
        doc_row.add_widget(self.doc_tipo_spinner)
        doc_row.add_widget(self.doc_numero_input)

        self.password_input = TextInput(
            hint_text="Contraseña",
            password=True,
            multiline=False,
            size_hint=(1, 0.08),
            font_size=dp(14)
        )

        self.role_spinner = Spinner(
            text="Estudiante",
            values=("Estudiante", "Profesor"),
            size_hint=(1, 0.08),
            font_size=dp(14),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )

        self.message_label = Label(
            text="",
            color=(0, 0, 0, 1),
            size_hint=(1, 0.08),
            font_size=dp(13)
        )

        self.register_btn = Button(
            text="REGISTRARSE",
            font_size=dp(16),
            size_hint=(1, 0.1),
            background_color=(0.6, 0.95, 0.65, 1),
            background_normal='',
            color=(1, 1, 1, 1)
        )
        self.register_btn.bind(on_press=self.do_register)

        back_btn = Button(
            text="VOLVER",
            font_size=dp(16),
            size_hint=(1, 0.08),
            background_color=(0.94, 0.94, 0.94, 1),
            background_normal='',
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())

        layout.add_widget(title)
        layout.add_widget(self.fullname_input)
        layout.add_widget(self.username_input)
        layout.add_widget(self.email_input)
        layout.add_widget(doc_row)
        layout.add_widget(self.password_input)
        layout.add_widget(self.role_spinner)
        layout.add_widget(self.message_label)
        layout.add_widget(self.register_btn)
        layout.add_widget(back_btn)

        self.add_widget(layout)

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def on_enter(self, *args):
        self.clear_inputs()
        self._show_message("", error=False)
        self.register_btn.disabled = False

    # ------------------------------------------------------------------
    # Register — validate on main thread, network on background thread
    # ------------------------------------------------------------------

    def do_register(self, instance):
        fullname = self.fullname_input.text.strip()
        username = self.username_input.text.strip()
        email = self.email_input.text.strip()
        password = self.password_input.text.strip()
        doc_tipo = self.doc_tipo_spinner.text.strip()
        doc_numero = self.doc_numero_input.text.strip()
        role = "profesor" if self.role_spinner.text == "Profesor" else "estudiante"

        if not all([fullname, username, email, password, doc_numero]):
            self._show_message("Completa todos los campos", error=True)
            return

        api_url = App.get_running_app().api_url
        self.register_btn.disabled = True
        self._show_message("Registrando...", error=False)

        threading.Thread(
            target=self._register_thread,
            args=(fullname, username, email, password, role, doc_tipo, doc_numero, api_url),
            daemon=True
        ).start()

    def _register_request(self, payload, api_url):
        urls = [api_url.rstrip("/")]
        if "127.0.0.1" in api_url:
            urls.append(api_url.replace("127.0.0.1", "localhost").rstrip("/"))
        elif "localhost" in api_url:
            urls.append(api_url.replace("localhost", "127.0.0.1").rstrip("/"))

        for base_url in urls:
            try:
                return requests.post(
                    f"{base_url}/register",
                    json=payload,
                    timeout=10,
                )
            except requests.exceptions.ConnectionError:
                continue

        raise requests.exceptions.ConnectionError()

    def _register_thread(self, fullname, username, email, password, role,
                         doc_tipo, doc_numero, api_url):
        def ui(fn):
            Clock.schedule_once(fn, 0)

        payload = {
            "full_name": fullname,
            "username": username,
            "email": email,
            "password": password,
            "role": role,
            "documento_tipo": doc_tipo,
            "documento_numero": doc_numero
        }

        try:
            response = self._register_request(payload, api_url)

            if response.status_code == 200:
                data = response.json()

                def on_success(dt):
                    App.get_running_app().set_user(data["user"], data["access_token"])
                    self.clear_inputs()
                    self._show_message("¡Registro exitoso!", error=False)
                    self.register_btn.disabled = False
                    self.manager.current = "home"

                ui(on_success)
                return

            try:
                detail = response.json().get("detail", "Error en registro")
            except Exception:
                detail_text = response.text.strip()
                detail = detail_text or f"Error {response.status_code}"

            def on_error(dt):
                self._show_message(detail, error=True)
                self.register_btn.disabled = False

            ui(on_error)

        except requests.exceptions.ConnectionError:
            def on_conn(dt):
                self._show_message(
                    "No se pudo conectar al servidor. Verifica que el backend esté corriendo en http://localhost:8000",
                    error=True
                )
                self.register_btn.disabled = False
            ui(on_conn)

        except requests.exceptions.Timeout:
            def on_timeout(dt):
                self._show_message("Tiempo de espera agotado. Intenta de nuevo.", error=True)
                self.register_btn.disabled = False
            ui(on_timeout)

        except Exception as e:
            def on_exc(dt):
                self._show_message(f"Error: {str(e)}", error=True)
                self.register_btn.disabled = False
            ui(on_exc)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _show_message(self, text, error=False):
        self.message_label.text = text
        self.message_label.color = (1, 0.3, 0.3, 1) if error else (0.3, 1, 0.3, 1)

    def clear_inputs(self):
        self.fullname_input.text = ""
        self.username_input.text = ""
        self.email_input.text = ""
        self.doc_numero_input.text = ""
        self.password_input.text = ""
        self.doc_tipo_spinner.text = "CC"
        self.role_spinner.text = "Estudiante"

    def go_back(self):
        self.manager.current = "welcome"
