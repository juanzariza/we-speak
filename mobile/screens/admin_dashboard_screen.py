from .base_screen import BaseScreen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.metrics import dp

class AdminDashboardScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(10))

        title = Label(
            text="Panel Administrativo",
            font_size=dp(24),
            color=(0, 0, 0, 1),
            size_hint=(1, 0.15)
        )
        description = Label(
            text="Esta sección es para funciones de administrador.",
            font_size=dp(16),
            color=(0, 0, 0, 1),
            size_hint=(1, 0.15)
        )
        back_button = Button(
            text="VOLVER",
            font_size=dp(18),
            size_hint=(1, 0.1),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        back_button.bind(on_press=self.go_back)

        layout.add_widget(title)
        layout.add_widget(description)
        layout.add_widget(back_button)
        self.add_widget(layout)

    def go_back(self, instance):
        if self.manager:
            self.manager.current = "home"
