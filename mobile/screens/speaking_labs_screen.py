from .base_screen import BaseScreen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
import os

class SpeakingLabsScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        content_dir = os.path.join(base_dir, "animaciones e imagenes")

        layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(12))

        header = BoxLayout(orientation="horizontal", size_hint=(1, 0.13), spacing=dp(10))
        title = Label(
            text="Speaking Labs",
            font_size=dp(26),
            bold=True,
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle"
        )
        title.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        header.add_widget(title)
        layout.add_widget(header)

        intro = Label(
            text="Explora ejercicios prácticos para mejorar tu pronunciación y fluidez oral.",
            font_size=dp(16),
            color=(0.1, 0.1, 0.1, 1),
            size_hint=(1, None),
            height=dp(50),
            halign="left",
            valign="top"
        )
        intro.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        layout.add_widget(intro)

        image_path = os.path.join(content_dir, "speakinglabs.gif")
        if os.path.exists(image_path):
            illustration = Image(
                source=image_path,
                allow_stretch=True,
                keep_ratio=True,
                size_hint=(1, 0.28)
            )
            layout.add_widget(illustration)

        self.scroll = ScrollView(size_hint=(1, 0.55))
        self.scroll_content = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(14),
            padding=dp(5)
        )
        self.scroll_content.bind(minimum_height=self.scroll_content.setter("height"))

        exercises = [
            {
                "title": "Pronunciación de sonidos",
                "description": "Escucha y repite frases cortas para afinar tu entonación y ritmo.",
                "button_text": "EMPEZAR" 
            },
            {
                "title": "Roleplay en inglés",
                "description": "Practica conversaciones reales con situaciones del día a día.",
                "button_text": "INICIAR" 
            },
            {
                "title": "Grabaciones rápidas",
                "description": "Graba tu voz y compara tu pronunciación con ejemplos nativos.",
                "button_text": "GRABAR" 
            },
            {
                "title": "Consejos de pronunciación",
                "description": "Aprende los trucos más importantes para pronunciar con más claridad.",
                "button_text": "VER CONSEJOS" 
            }
        ]

        for exercise in exercises:
            card = self._build_exercise_card(exercise)
            self.scroll_content.add_widget(card)

        self.scroll.add_widget(self.scroll_content)
        layout.add_widget(self.scroll)

        back_btn = Button(
            text="VOLVER",
            font_size=dp(16),
            size_hint=(1, None),
            height=dp(50),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())
        layout.add_widget(back_btn)

        self.add_widget(layout)

    def _build_exercise_card(self, exercise):
        card = BoxLayout(orientation="vertical", size_hint=(1, None), height=dp(150), padding=dp(12), spacing=dp(8))
        card_canvas = card.canvas.before
        from kivy.graphics import Color, RoundedRectangle
        with card.canvas.before:
            Color(0.95, 0.95, 0.95, 1)
            card.rect = RoundedRectangle(radius=[dp(16)])

        card.bind(pos=self._update_card_rect, size=self._update_card_rect)

        title = Label(
            text=exercise["title"],
            font_size=dp(18),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, None),
            height=dp(28),
            halign="left",
            valign="middle"
        )
        title.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        description = Label(
            text=exercise["description"],
            font_size=dp(14),
            color=(0.2, 0.2, 0.2, 1),
            size_hint=(1, None),
            height=dp(48),
            halign="left",
            valign="top"
        )
        description.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        action_btn = Button(
            text=exercise["button_text"],
            font_size=dp(14),
            size_hint=(1, None),
            height=dp(38),
            background_color=(0.6, 0.95, 0.65, 1),
            color=(1, 1, 1, 1)
        )
        action_btn.bind(on_press=self._on_exercise_pressed)

        card.add_widget(title)
        card.add_widget(description)
        card.add_widget(action_btn)
        return card

    def _update_card_rect(self, instance, value):
        instance.rect.pos = instance.pos
        instance.rect.size = instance.size

    def _on_exercise_pressed(self, instance):
        print(f"Ejercicio seleccionado: {instance.text}")

    def go_back(self):
        self.manager.current = "home"
