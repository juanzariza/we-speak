from .base_screen import BaseScreen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import Image
from kivy.uix.widget import Widget
from kivy.uix.behaviors import ButtonBehavior
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.app import App
import os

class MenuCard(ButtonBehavior, BoxLayout):
    def __init__(self, title, description, image_source, icon_source=None, callback=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = dp(10)
        self.spacing = dp(8)
        self.size_hint = (1, None)
        self.height = dp(198)

        with self.canvas.before:
            Color(0.93, 0.93, 0.93, 1)
            self.rect = RoundedRectangle(size=self.size, pos=self.pos, radius=[dp(20)])
        self.bind(pos=self._update_rect, size=self._update_rect)

        self.image = Image(
            source=image_source,
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(1, 0.52)
        )
        self.title_icon = None
        if icon_source:
            self.title_icon = Image(
                source=icon_source,
                allow_stretch=True,
                keep_ratio=True,
                size_hint=(1, 0.16)
            )
        self.title_label = Label(
            text=title,
            font_size=dp(16),
            bold=True,
            color=(0, 0, 0, 1),
            halign="center",
            valign="middle",
            size_hint=(1, 0.16)
        )
        self.desc_label = Label(
            text=description,
            font_size=dp(12),
            color=(0, 0, 0, 1),
            halign="center",
            valign="middle",
            size_hint=(1, 0.16)
        )

        for label in (self.title_label, self.desc_label):
            label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        self.add_widget(self.image)
        if self.title_icon:
            self.add_widget(self.title_icon)
        self.add_widget(self.title_label)
        self.add_widget(self.desc_label)

        if callback:
            self.bind(on_press=lambda instance: callback())

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

class LevelProgressBar(Widget):
    def __init__(self, value=0, max=100, **kwargs):
        super().__init__(**kwargs)
        self._value = value
        self._max = max
        with self.canvas:
            Color(0.9, 0.9, 0.9, 1)
            self.bg_rect = RoundedRectangle(radius=[dp(6)])
            Color(0.7, 1, 0.6, 1)
            self.fill_rect = RoundedRectangle(radius=[dp(6)])
        self.bind(pos=self._update_rect, size=self._update_rect)

    def _update_rect(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        fill_width = 0 if self._max == 0 else self.width * min(max(self._value / self._max, 0), 1)
        self.fill_rect.pos = self.pos
        self.fill_rect.size = (fill_width, self.height)

    def set_value(self, value):
        self._value = min(max(value, 0), self._max)
        self._update_rect()

    def set_max(self, max_value):
        self._max = max_value
        self._update_rect()


class HomeScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(10))

        header = BoxLayout(orientation="horizontal", size_hint=(1, None), height=dp(70))
        self.user_label = Label(
            text="",
            font_size=dp(18),
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle",
            size_hint=(0.7, 1)
        )
        self.level_label = Label(
            text="",
            font_size=dp(16),
            color=(0, 0, 0, 1),
            halign="center",
            valign="middle",
            size_hint=(1, None),
            height=dp(28)
        )
        self.level_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        level_box = BoxLayout(orientation="vertical", size_hint=(0.3, 1), spacing=dp(6))
        level_box.add_widget(self.level_label)
        self.level_progress = LevelProgressBar(value=0, max=100, size_hint=(1, None), height=dp(12))
        level_box.add_widget(self.level_progress)

        self.user_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        header.add_widget(self.user_label)
        header.add_widget(level_box)

        stats = BoxLayout(orientation="horizontal", size_hint=(1, 0.12), spacing=dp(10))
        streak_box = BoxLayout(orientation="horizontal", spacing=dp(8), size_hint=(0.5, 1), padding=(dp(10), 0))
        streak_icon = Image(
            source=os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")), "iconos", "dias.png"),
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(None, None),
            width=dp(30),
            height=dp(30),
            pos_hint={"center_y": 0.5}
        )
        self.streak_label = Label(
            text="0 dias",
            font_size=dp(16),
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle",
            size_hint_y=1
        )
        self.streak_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        streak_box.add_widget(streak_icon)
        streak_box.add_widget(self.streak_label)

        xp_box = BoxLayout(orientation="horizontal", spacing=dp(8), size_hint=(0.5, 1), padding=(dp(10), 0))
        xp_icon = Image(
            source=os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")), "iconos", "xp.png"),
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(None, None),
            width=dp(30),
            height=dp(30),
            pos_hint={"center_y": 0.5}
        )
        self.xp_label = Label(
            text="0 XP",
            font_size=dp(16),
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle",
            size_hint_y=1
        )
        self.xp_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        xp_box.add_widget(xp_icon)
        xp_box.add_widget(self.xp_label)

        stats.add_widget(streak_box)
        stats.add_widget(xp_box)

        menu_scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False)
        menu_grid = GridLayout(
            cols=2,
            spacing=dp(12),
            padding=dp(5),
            size_hint=(1, None)
        )
        menu_grid.bind(minimum_height=menu_grid.setter('height'))

        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        gif_dir = os.path.join(base_dir, "animaciones e imagenes")

        lessons_card = MenuCard(
            title="LECCIONES",
            description="Aprende nuevos conceptos",
            image_source=os.path.join(gif_dir, "lecciones.gif"),
            callback=self.go_to_lessons
        )
        speaking_labs_card = MenuCard(
            title="SPEAKING LABS",
            description="Practica tu pronunciación",
            image_source=os.path.join(gif_dir, "speakinglabs.gif"),
            callback=self.go_to_speaking_labs
        )
        quiz_card = MenuCard(
            title="QUIZ",
            description="Pon a prueba tu conocimiento",
            image_source=os.path.join(gif_dir, "quiz.gif"),
            callback=self.go_to_quiz
        )
        profile_card = MenuCard(
            title="PERFIL",
            description="Tu progreso y logros",
            image_source=os.path.join(gif_dir, "perfil.gif"),
            callback=self.go_to_profile
        )
        chatbot_card = MenuCard(
            title="ASISTENTE IA",
            description="Tu ayudante personal",
            image_source=os.path.join(gif_dir, "asistenteconia.gif"),
            callback=self.go_to_chatbot
        )

        menu_grid.add_widget(lessons_card)
        menu_grid.add_widget(speaking_labs_card)
        menu_grid.add_widget(quiz_card)
        menu_grid.add_widget(profile_card)
        menu_grid.add_widget(chatbot_card)
        menu_scroll.add_widget(menu_grid)

        logout_btn = Button(
            text="CERRAR SESION",
            font_size=dp(16),
            size_hint=(1, None),
            height=dp(50),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        logout_btn.bind(on_press=self.logout)

        layout.add_widget(header)
        layout.add_widget(stats)
        layout.add_widget(menu_scroll)
        layout.add_widget(logout_btn)

        self.add_widget(layout)

    def on_enter(self):
        app = App.get_running_app()
        if app.current_user:
            display_name = app.current_user.get('full_name') or app.current_user.get('username', 'Usuario')
            self.user_label.text = f"¡Hola, {display_name}!"
            current_level = app.current_user.get('level', 1)
            current_xp = app.current_user.get('xp', 0)
            self.level_label.text = f"Nivel {current_level}"
            xp_for_next = current_level * 100
            self.level_progress.set_max(xp_for_next)
            self.level_progress.set_value(current_xp % xp_for_next if xp_for_next else 0)
            self.streak_label.text = f"{app.current_user.get('streak_days', 0)} dias"
            self.xp_label.text = f"{current_xp} XP"

    def go_to_lessons(self):
        self.manager.current = "lessons"

    def go_to_speaking_labs(self):
        if self.manager.has_screen("speaking_labs"):
            self.manager.current = "speaking_labs"
        else:
            print("La pantalla 'speaking_labs' aún no está creada.")

    def go_to_quiz(self):
        self.manager.current = "quiz"

    def go_to_profile(self):
        self.manager.current = "profile"

    def go_to_chatbot(self):
        self.manager.current = "chatbot"

    def logout(self, instance):
        app = App.get_running_app()
        app.logout()
        self.manager.current = "welcome"
