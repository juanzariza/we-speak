from .base_screen import BaseScreen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
import requests
from kivy.app import App
import os

class LessonsScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(10))

        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        icon_dir = os.path.join(base_dir, "iconos")

        # Header
        header = BoxLayout(orientation="horizontal", size_hint=(1, 0.12), spacing=dp(10))
        header_icon = Image(
            source=os.path.join(icon_dir, "lecciones.png"),
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(None, 1),
            width=dp(60)
        )
        title = Label(
            text="Lecciones",
            font_size=dp(24),
            bold=True,
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle"
        )
        title.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        header.add_widget(header_icon)
        header.add_widget(title)

        # Level filter buttons
        levels_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.08), spacing=dp(5))
        self.principiante_btn = Button(text="Principiante", size_hint=(0.33, 1))
        self.principiante_btn.bind(on_press=lambda x: self.filter_by_level("PRINCIPIANTE"))
        self.intermedio_btn = Button(text="Intermedio", size_hint=(0.33, 1))
        self.intermedio_btn.bind(on_press=lambda x: self.filter_by_level("INTERMEDIO"))
        self.avanzado_btn = Button(text="Avanzado", size_hint=(0.34, 1))
        self.avanzado_btn.bind(on_press=lambda x: self.filter_by_level("AVANZADO"))

        levels_layout.add_widget(self.principiante_btn)
        levels_layout.add_widget(self.intermedio_btn)
        levels_layout.add_widget(self.avanzado_btn)

        # Lessons scroll view
        self.scroll = ScrollView(size_hint=(1, 0.67))
        self.lessons_layout = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(10),
            padding=dp(5)
        )
        self.lessons_layout.bind(minimum_height=self.lessons_layout.setter("height"))
        self.scroll.add_widget(self.lessons_layout)

        back_btn = Button(
            text="VOLVER",
            font_size=dp(16),
            size_hint=(1, 0.08),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())

        layout.add_widget(header)
        layout.add_widget(levels_layout)
        layout.add_widget(self.scroll)
        layout.add_widget(back_btn)

        self.add_widget(layout)
        self.current_level = None

    def on_enter(self):
        # Default: show principiante lessons
        self.filter_by_level("PRINCIPIANTE")

    def filter_by_level(self, level):
        """Filter lessons by learning level"""
        self.current_level = level
        self.load_lessons(level=level)

        # Update button styles
        for btn in [self.principiante_btn, self.intermedio_btn, self.avanzado_btn]:
            btn.background_color = (0.94, 0.94, 0.94, 1)

        if level == "PRINCIPIANTE":
            self.principiante_btn.background_color = (0.6, 0.95, 0.65, 1)
        elif level == "INTERMEDIO":
            self.intermedio_btn.background_color = (0.6, 0.95, 0.65, 1)
        elif level == "AVANZADO":
            self.avanzado_btn.background_color = (0.6, 0.95, 0.65, 1)

    def load_lessons(self, level=None):
        self.lessons_layout.clear_widgets()
        app = App.get_running_app()

        try:
            url = f"{app.api_url}/lessons"
            if level:
                url += f"?level={level}"

            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                lessons = response.json()
                if not lessons:
                    self.lessons_layout.add_widget(
                        Label(text="No hay lecciones en este nivel", color=(0.5, 0.5, 0.5, 1), size_hint_y=None, height=dp(50))
                    )
                else:
                    for lesson in lessons:
                        btn = LessonButton(lesson=lesson, screen=self)
                        self.lessons_layout.add_widget(btn)
            else:
                self.lessons_layout.add_widget(
                    Label(text="Error al cargar lecciones", color=(1, 0.3, 0.3, 1))
                )
        except Exception as e:
            self.lessons_layout.add_widget(
                Label(text=f"Error: {str(e)}", color=(1, 0.3, 0.3, 1))
            )

    def go_back(self):
        self.manager.current = "home"

class LessonButton(Button):
    def __init__(self, lesson, screen, **kwargs):
        super().__init__(**kwargs)
        self.lesson = lesson
        self.screen = screen
        level = lesson.get("level", "principiante").capitalize()
        module = lesson.get("module", "")
        self.text = f"{lesson['title']}\n{module} - {level}"
        self.size_hint = (1, None)
        self.height = dp(70)
        self.font_size = dp(16)
        self.background_color = (0.6, 0.95, 0.65, 1)
        self.color = (1, 1, 1, 1)
        self.bind(on_press=self.open_lesson)

    def open_lesson(self, instance):
        app = App.get_running_app()
        app.current_lesson = self.lesson
        self.screen.manager.get_screen("lesson_detail").load_lesson(self.lesson)
        self.screen.manager.current = "lesson_detail"

class LessonDetailScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(10))
        
        self.title_label = Label(
            text="",
            font_size=dp(22),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 0.1)
        )
        
        self.scroll = ScrollView(size_hint=(1, 0.6))
        self.content_label = Label(
            text="",
            font_size=dp(16),
            color=(0, 0, 0, 1),
            size_hint=(1, None),
            halign="left",
            valign="top",
            padding=(dp(10), dp(10))
        )
        self.content_label.bind(texture_size=self.content_label.setter("size"))
        self.scroll.add_widget(self.content_label)
        
        self.audio_btn = Button(
            text="🔊 Escuchar leccion",
            font_size=dp(16),
            size_hint=(1, 0.1),
            background_color=(0.6, 0.95, 0.65, 1),
            color=(1, 1, 1, 1)
        )
        self.audio_btn.bind(on_press=self.play_audio)
        
        complete_btn = Button(
            text="✅ MARCAR COMO COMPLETADA",
            font_size=dp(16),
            size_hint=(1, 0.1),
            background_color=(0.6, 0.95, 0.65, 1),
            color=(1, 1, 1, 1)
        )
        complete_btn.bind(on_press=self.complete_lesson)
        
        back_btn = Button(
            text="VOLVER",
            font_size=dp(16),
            size_hint=(1, 0.1),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())
        
        layout.add_widget(self.title_label)
        layout.add_widget(self.scroll)
        layout.add_widget(self.audio_btn)
        layout.add_widget(complete_btn)
        layout.add_widget(back_btn)
        
        self.add_widget(layout)
    
    def load_lesson(self, lesson):
        self.title_label.text = lesson["title"]
        self.content_label.text = lesson["content"]
        if lesson.get("audio_url"):
            self.audio_btn.disabled = False
            self.audio_btn.background_color = (0.3, 0.6, 0.3, 1)
        else:
            self.audio_btn.disabled = True
            self.audio_btn.background_color = (0.4, 0.4, 0.4, 1)
    
    def play_audio(self, instance):
        pass
    
    def complete_lesson(self, instance):
        app = App.get_running_app()
        try:
            response = requests.post(
                f"{app.api_url}/lessons/{app.current_lesson['id']}/complete",
                params={"user_id": app.current_user["id"]},
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                xp_gained = data.get('new_xp', 0) - (app.current_user.get('xp', 0))
                new_message = f"\n\n✅ {data['message']}\nNuvo XP: {data['new_xp']}\nNivel: {data['new_level']}"
                self.content_label.text += new_message
                # Update user data in app
                app.current_user['xp'] = data['new_xp']
                app.current_user['level'] = data['new_level']
            else:
                self.content_label.text += f"\n\n❌ Error: {response.status_code}"
        except Exception as e:
            self.content_label.text += f"\n\n❌ Error: {str(e)}"
    
    def go_back(self):
        self.manager.current = "lessons"
