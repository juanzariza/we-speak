import os

from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.animation import Animation
from kivy.metrics import dp
from .base_screen import BaseScreen

class WelcomeScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = FloatLayout()

        assets_dir = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..', 'animaciones e imagenes'))
        boty_gif = os.path.join(assets_dir, 'boty.gif')
        sena_logo_path = os.path.join(assets_dir, 'logo sena.png')

        boty_image = Image(
            source=boty_gif,
            anim_delay=0.05,
            size_hint=(0.7, 0.4),
            pos_hint={'center_x': 0.5, 'center_y': 0.72}
        )

        sena_logo = Image(
            source=sena_logo_path,
            size_hint=(None, None),
            size=(dp(120), dp(120)),
            pos_hint={'center_x': 0.5, 'center_y': 0.42}
        )

        anim = Animation(pos_hint={'center_x': 0.5, 'center_y': 0.48}, duration=2) + Animation(pos_hint={'center_x': 0.5, 'center_y': 0.44}, duration=2)
        anim.repeat = True
        anim.start(sena_logo)

        title = Label(
            text="WE SPEAK",
            font_size=dp(40),
            bold=True,
            color=(0, 0, 0, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.30}
        )

        subtitle = Label(
            text="Aprende con BOTY, tu Asistente IA",
            font_size=dp(16),
            color=(0, 0, 0, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.25}
        )

        start_btn = Button(
            text="COMENZAR",
            font_size=dp(18),
            size_hint=(0.8, 0.08),
            pos_hint={'center_x': 0.5, 'center_y': 0.14},
            background_color=(0.6, 0.95, 0.65, 1),
            background_normal='',
            color=(1, 1, 1, 1)
        )
        start_btn.bind(on_press=lambda x: self.go_to_login())

        register_btn = Button(
            text="CREAR CUENTA",
            font_size=dp(16),
            size_hint=(0.8, 0.08),
            pos_hint={'center_x': 0.5, 'center_y': 0.06},
            background_color=(0.94, 0.94, 0.94, 1),
            background_normal='',
            color=(0.1, 0.1, 0.1, 1)
        )
        register_btn.bind(on_press=lambda x: self.go_to_register())

        layout.add_widget(boty_image)
        layout.add_widget(sena_logo)
        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(start_btn)
        layout.add_widget(register_btn)

        self.add_widget(layout)

    def _update_background(self, *args):
        self._bg_rect.pos = self.pos
        self._bg_rect.size = self.size
        self._top_curve.pos = (self.x - self.width * 0.15, self.y + self.height * 0.46)
        self._top_curve.size = (self.width * 1.3, self.height * 0.6)
        self._top_glow.pos = (self.x - self.width * 0.3, self.y + self.height * 0.60)
        self._top_glow.size = (self.width * 1.6, self.height * 0.55)
        self._bottom_curve.pos = (self.x - self.width * 0.15, self.y - self.height * 0.24)
        self._bottom_curve.size = (self.width * 1.3, self.height * 0.48)

    def go_to_login(self):
        self.manager.current = "login"

    def go_to_register(self):
        self.manager.current = "register"
