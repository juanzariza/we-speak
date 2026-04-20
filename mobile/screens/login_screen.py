import threading

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.storage.jsonstore import JsonStore
from kivy.app import App
from .base_screen import BaseScreen
import requests

_STORE = JsonStore('user_data.json')


class LoginScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(14))

        title = Label(
            text="Iniciar Sesión",
            font_size=dp(28),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 0.14)
        )

        self.documento_input = TextInput(
            hint_text="Usuario, email o documento",
            multiline=False,
            size_hint=(1, 0.1),
            font_size=dp(16)
        )

        self.password_input = TextInput(
            hint_text="Contraseña",
            password=True,
            multiline=False,
            size_hint=(1, 0.1),
            font_size=dp(16)
        )

        # Fila "Recordar documento"
        remember_row = BoxLayout(orientation="horizontal", size_hint=(1, 0.08), spacing=dp(6))
        self.remember_checkbox = CheckBox(size_hint=(0.12, 1), active=False)
        remember_lbl = Label(
            text="Recordar número de documento",
            font_size=dp(13),
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle",
            size_hint=(0.88, 1)
        )
        remember_lbl.bind(size=remember_lbl.setter('text_size'))
        remember_row.add_widget(self.remember_checkbox)
        remember_row.add_widget(remember_lbl)

        self.error_label = Label(
            text="",
            color=(1, 0.3, 0.3, 1),
            size_hint=(1, 0.1),
            font_size=dp(14)
        )

        self.login_btn = Button(
            text="INGRESAR",
            font_size=dp(18),
            size_hint=(1, 0.12),
            background_color=(0.6, 0.95, 0.65, 1),
            background_normal='',
            color=(1, 1, 1, 1)
        )
        self.login_btn.bind(on_press=self.do_login)

        forgot_btn = Button(
            text="¿Olvidaste tu contraseña?",
            font_size=dp(14),
            size_hint=(1, 0.09),
            background_color=(0, 0, 0, 0),
            color=(0.5, 0.8, 1, 1)
        )
        forgot_btn.bind(on_press=lambda x: self.go_recovery())

        back_btn = Button(
            text="VOLVER",
            font_size=dp(16),
            size_hint=(1, 0.09),
            background_color=(0.94, 0.94, 0.94, 1),
            background_normal='',
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())

        layout.add_widget(title)
        layout.add_widget(self.documento_input)
        layout.add_widget(self.password_input)
        layout.add_widget(remember_row)
        layout.add_widget(self.error_label)
        layout.add_widget(self.login_btn)
        layout.add_widget(forgot_btn)
        layout.add_widget(back_btn)

        self.add_widget(layout)

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def on_enter(self, *args):
        self.error_label.text = ""
        self.login_btn.disabled = False
        try:
            if _STORE.exists('remembered_documento'):
                saved = _STORE.get('remembered_documento').get('documento', '')
                if saved:
                    self.documento_input.text = saved
                    self.remember_checkbox.active = True
                    return
        except Exception:
            pass
        self.remember_checkbox.active = False

    # ------------------------------------------------------------------
    # Login — validate on main thread, network on background thread
    # ------------------------------------------------------------------

    def do_login(self, instance):
        documento = self.documento_input.text.strip()
        password = self.password_input.text.strip()

        if not documento or not password:
            self.error_label.text = "Completa todos los campos"
            return

        api_url = App.get_running_app().api_url
        self.login_btn.disabled = True
        self.error_label.text = "Iniciando sesión..."
        self.error_label.color = (0.8, 0.8, 0.8, 1)

        threading.Thread(
            target=self._login_thread,
            args=(documento, password, api_url),
            daemon=True
        ).start()

    def _login_thread(self, documento, password, api_url):
        def ui(fn):
            Clock.schedule_once(fn, 0)

        try:
            response = requests.post(
                f"{api_url}/login",
                json={"identifier": documento, "password": password},
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()

                def on_success(dt):
                    # Save / clear remembered documento
                    try:
                        if self.remember_checkbox.active:
                            _STORE.put('remembered_documento', documento=documento)
                        else:
                            if _STORE.exists('remembered_documento'):
                                _STORE.delete('remembered_documento')
                    except Exception:
                        pass

                    App.get_running_app().set_user(data["user"], data["access_token"])
                    self.password_input.text = ""
                    self.error_label.text = ""
                    self.login_btn.disabled = False
                    self.manager.current = "home"

                ui(on_success)

            else:
                try:
                    detail = response.json().get("detail", "Documento o contraseña incorrectos")
                except Exception:
                    detail = "Documento o contraseña incorrectos"

                def on_error(dt):
                    self.error_label.text = detail
                    self.error_label.color = (1, 0.3, 0.3, 1)
                    self.login_btn.disabled = False

                ui(on_error)

        except requests.exceptions.ConnectionError:
            def on_conn(dt):
                self.error_label.text = "No se pudo conectar al servidor"
                self.error_label.color = (1, 0.3, 0.3, 1)
                self.login_btn.disabled = False
            ui(on_conn)

        except requests.exceptions.Timeout:
            def on_timeout(dt):
                self.error_label.text = "Tiempo de espera agotado. Intenta de nuevo."
                self.error_label.color = (1, 0.3, 0.3, 1)
                self.login_btn.disabled = False
            ui(on_timeout)

        except Exception as e:
            def on_exc(dt):
                self.error_label.text = f"Error: {str(e)}"
                self.error_label.color = (1, 0.3, 0.3, 1)
                self.login_btn.disabled = False
            ui(on_exc)

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def go_recovery(self):
        self.manager.current = "recovery"

    def go_back(self):
        self.manager.current = "welcome"
