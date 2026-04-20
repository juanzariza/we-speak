from .base_screen import BaseScreen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.progressbar import ProgressBar
from kivy.uix.gridlayout import GridLayout
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
import requests
from kivy.app import App
import os

class ProfileScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(10))

        scroll = ScrollView(size_hint=(1, 0.88))
        content = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(12), padding=dp(15))
        content.bind(minimum_height=content.setter("height"))

        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        icon_dir = os.path.join(base_dir, "iconos")

        profile_card = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(10),
            size_hint=(1, None),
            height=dp(240)
        )
        with profile_card.canvas.before:
            Color(0.96, 0.96, 0.96, 1)
            self.profile_rect = RoundedRectangle(size=profile_card.size, pos=profile_card.pos, radius=[dp(20)])
        profile_card.bind(pos=self._update_profile_rect, size=self._update_profile_rect)

        self.avatar_image = Image(
            source=os.path.join(icon_dir, "hola_usuario.png"),
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(1, None),
            height=dp(100)
        )

        self.username_label = Label(
            text="",
            font_size=dp(22),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, None),
            height=dp(40),
            halign="center",
            valign="middle"
        )
        self.username_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        level_layout = BoxLayout(orientation="horizontal", size_hint=(1, None), height=dp(40), spacing=dp(10))
        self.level_label = Label(
            text="Nivel 1",
            font_size=dp(18),
            color=(0, 0, 0, 1),
            size_hint=(0.5, 1),
            halign="left",
            valign="middle"
        )
        self.xp_label = Label(
            text="0 XP",
            font_size=dp(18),
            color=(0, 0, 0, 1),
            size_hint=(0.5, 1),
            halign="right",
            valign="middle"
        )
        self.level_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        self.xp_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        level_layout.add_widget(self.level_label)
        level_layout.add_widget(self.xp_label)

        self.xp_progress = ProgressBar(max=100, size_hint=(1, None), height=dp(18))

        profile_card.add_widget(self.avatar_image)
        profile_card.add_widget(self.username_label)
        profile_card.add_widget(level_layout)
        profile_card.add_widget(self.xp_progress)

        content.add_widget(profile_card)

        stats_header = BoxLayout(orientation="horizontal", spacing=dp(8), size_hint=(1, None), height=dp(34))
        stats_icon = Image(
            source=os.path.join(icon_dir, "estadisticas.png"),
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(None, None),
            width=dp(28),
            height=dp(28)
        )
        stats_title = Label(
            text="Estadísticas",
            font_size=dp(18),
            bold=True,
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle",
            size_hint=(1, 1)
        )
        stats_title.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        stats_header.add_widget(stats_icon)
        stats_header.add_widget(stats_title)
        content.add_widget(stats_header)

        stats_layout = GridLayout(cols=2, spacing=dp(10), size_hint=(1, None), height=dp(120))
        self.streak_card = StatCard(title="Racha", icon_source=os.path.join(icon_dir, "dias.png"))
        self.lessons_card = StatCard(title="Lecciones", icon_source=os.path.join(icon_dir, "lecciones.png"))
        stats_layout.add_widget(self.streak_card)
        stats_layout.add_widget(self.lessons_card)
        content.add_widget(stats_layout)

        achievements_header = BoxLayout(orientation="horizontal", spacing=dp(8), size_hint=(1, None), height=dp(34))
        achievements_icon = Image(
            source=os.path.join(icon_dir, "logros.png"),
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(None, None),
            width=dp(28),
            height=dp(28)
        )
        achievements_title = Label(
            text="Logros",
            font_size=dp(18),
            bold=True,
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle",
            size_hint=(1, 1)
        )
        achievements_title.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        achievements_header.add_widget(achievements_icon)
        achievements_header.add_widget(achievements_title)
        content.add_widget(achievements_header)

        self.achievements_layout = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(8)
        )
        self.achievements_layout.bind(minimum_height=self.achievements_layout.setter("height"))
        content.add_widget(self.achievements_layout)

        scroll.add_widget(content)

        back_btn = Button(
            text="VOLVER",
            font_size=dp(16),
            size_hint=(1, None),
            height=dp(52),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())

        layout.add_widget(scroll)
        layout.add_widget(back_btn)

        self.add_widget(layout)

    def _update_profile_rect(self, instance, value):
        self.profile_rect.pos = instance.pos
        self.profile_rect.size = instance.size

    def on_enter(self):
        self.load_profile()

    def load_profile(self):
        app = App.get_running_app()
        if not app.current_user:
            return

        self.username_label.text = app.current_user.get("full_name", app.current_user.get("username", ""))
        self.level_label.text = f"Nivel {app.current_user.get('level', 1)}"
        self.xp_label.text = f"{app.current_user.get('xp', 0)} XP"

        xp = app.current_user.get("xp", 0)
        xp_for_next_level = app.current_user.get("level", 1) * 100
        self.xp_progress.max = xp_for_next_level
        self.xp_progress.value = xp % xp_for_next_level

        self.streak_card.set_value(str(app.current_user.get("streak_days", 0)))
        self.lessons_card.set_value(str(app.current_user.get("lessons_completed", 0)))

        try:
            response = requests.get(
                f"{app.api_url}/users/{app.current_user['id']}/achievements",
                timeout=10
            )
            if response.status_code == 200:
                achievements = response.json()
                self.achievements_layout.clear_widgets()
                for ach in achievements:
                    ach_widget = AchievementWidget(ach, icon_source=os.path.join(icon_dir, "logros.png"))
                    self.achievements_layout.add_widget(ach_widget)
        except:
            pass

    def go_back(self):
        self.manager.current = "home"

class StatCard(BoxLayout):
    def __init__(self, title, icon_source=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = dp(12)
        self.spacing = dp(6)
        self.size_hint = (1, None)
        self.height = dp(120)

        with self.canvas.before:
            Color(0.95, 0.95, 0.95, 1)
            self.rect = RoundedRectangle(size=self.size, pos=self.pos, radius=[dp(16)])
        self.bind(size=self._update_rect, pos=self._update_rect)

        if icon_source:
            self.icon_widget = Image(
                source=icon_source,
                allow_stretch=True,
                keep_ratio=True,
                size_hint=(1, 0.5)
            )
        else:
            self.icon_widget = Label(
                text="",
                font_size=dp(30),
                color=(0, 0, 0, 1),
                size_hint=(1, 0.5),
                halign="center",
                valign="middle"
            )
            self.icon_widget.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        self.value_label = Label(
            text="0",
            font_size=dp(20),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 0.5),
            halign="center",
            valign="middle"
        )
        self.value_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        self.add_widget(self.icon_widget)
        self.add_widget(self.value_label)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

    def set_value(self, value):
        self.value_label.text = value

class AchievementWidget(BoxLayout):
    def __init__(self, achievement_data, icon_source=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.padding = dp(10)
        self.spacing = dp(10)
        self.size_hint_y = None
        self.height = dp(70)

        with self.canvas.before:
            Color(1, 0.4, 0, 1)
            self.rect = RoundedRectangle(size=self.size, pos=self.pos, radius=[dp(12)])
        self.bind(size=self._update_rect, pos=self._update_rect)

        if icon_source:
            icon = Image(
                source=icon_source,
                allow_stretch=True,
                keep_ratio=True,
                size_hint=(0.2, 1)
            )
        else:
            icon = Label(
                text=achievement_data.get("icon", "🏆"),
                font_size=dp(30),
                size_hint=(0.2, 1),
                halign="center",
                valign="middle"
            )
            icon.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        info_layout = BoxLayout(orientation="vertical", size_hint=(0.8, 1), spacing=dp(4))

        name_label = Label(
            text=achievement_data.get("name", ""),
            font_size=dp(16),
            bold=True,
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle",
            size_hint=(1, 0.5)
        )
        name_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        desc_label = Label(
            text=achievement_data.get("description", ""),
            font_size=dp(12),
            color=(0, 0, 0, 1),
            halign="left",
            valign="top",
            size_hint=(1, 0.5)
        )
        desc_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))

        info_layout.add_widget(name_label)
        info_layout.add_widget(desc_label)

        self.add_widget(icon)
        self.add_widget(info_layout)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
