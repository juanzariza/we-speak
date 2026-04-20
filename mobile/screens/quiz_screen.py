from .base_screen import BaseScreen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from kivy.graphics import Color, RoundedRectangle
import requests
from kivy.app import App
import os

class QuizScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(10))
        
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        icon_dir = os.path.join(base_dir, "iconos")

        header = BoxLayout(orientation="horizontal", size_hint=(1, 0.12), spacing=dp(10))
        header_icon = Image(
            source=os.path.join(icon_dir, "quiz.png"),
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(None, 1),
            width=dp(60)
        )
        title = Label(
            text="Quiz",
            font_size=dp(24),
            bold=True,
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle"
        )
        title.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        header.add_widget(header_icon)
        header.add_widget(title)

        self.scroll = ScrollView(size_hint=(1, 0.7))
        self.quizzes_layout = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(14),
            padding=(dp(12), dp(12), dp(12), dp(12))
        )
        self.quizzes_layout.bind(minimum_height=self.quizzes_layout.setter("height"))
        self.scroll.add_widget(self.quizzes_layout)
        
        back_btn = Button(
            text="VOLVER",
            font_size=dp(16),
            size_hint=(1, 0.1),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())
        
        layout.add_widget(header)
        layout.add_widget(self.scroll)
        layout.add_widget(back_btn)
        
        self.add_widget(layout)
    
    def on_enter(self):
        self.load_quizzes()
    
    def load_quizzes(self):
        self.quizzes_layout.clear_widgets()
        app = App.get_running_app()
        
        try:
            response = requests.get(f"{app.api_url}/quizzes", timeout=10)
            if response.status_code == 200:
                quizzes = response.json()
                if not quizzes:
                    self.quizzes_layout.add_widget(
                        Label(text="No hay quizzes disponibles.", color=(0, 0, 0, 1))
                    )
                else:
                    for quiz in quizzes:
                        btn = QuizButton(quiz=quiz, screen=self)
                        self.quizzes_layout.add_widget(btn)
            else:
                self.quizzes_layout.add_widget(
                    Label(text="Error al cargar quizzes", color=(1, 0.3, 0.3, 1))
                )
        except Exception as e:
            self.quizzes_layout.add_widget(
                Label(text=f"Error: {str(e)}", color=(1, 0.3, 0.3, 1))
            )
    
    def go_back(self):
        self.manager.current = "home"

class QuizButton(Button):
    def __init__(self, quiz, screen, **kwargs):
        super().__init__(**kwargs)
        self.quiz = quiz
        self.screen = screen
        self.text = f"{quiz['title']}\n{quiz['questions_count']} preguntas"
        self.size_hint = (1, None)
        self.height = dp(80)
        self.font_size = dp(16)
        self.background_color = (0.6, 0.95, 0.65, 1)
        self.color = (1, 1, 1, 1)
        self.halign = "left"
        self.valign = "middle"
        self.text_size = (self.width - dp(24), self.height)
        self.bind(size=lambda inst, *_: setattr(inst, "text_size", (inst.width - dp(24), inst.height)))
        self.bind(on_press=self.start_quiz)
    
    def start_quiz(self, instance):
        app = App.get_running_app()
        app.current_quiz = self.quiz
        self.screen.manager.get_screen("quiz_result").load_quiz(self.quiz)
        self.screen.manager.current = "quiz_result"

class QuizResultScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(10))
        
        self.title_label = Label(
            text="",
            font_size=dp(20),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, 0.1),
            halign="left",
            valign="middle"
        )
        self.title_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        
        self.scroll = ScrollView(size_hint=(1, 0.65))
        self.questions_layout = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(16),
            padding=(dp(10), dp(10), dp(10), dp(10))
        )
        self.questions_layout.bind(minimum_height=self.questions_layout.setter("height"))
        self.scroll.add_widget(self.questions_layout)
        
        submit_btn = Button(
            text="ENVIAR RESPUESTAS",
            font_size=dp(16),
            size_hint=(1, 0.1),
            background_color=(0.6, 0.95, 0.65, 1),
            color=(1, 1, 1, 1)
        )
        submit_btn.bind(on_press=self.submit_answers)
        
        self.result_label = Label(
            text="",
            font_size=dp(18),
            size_hint=(1, None),
            height=dp(60),
            halign="center",
            valign="middle"
        )
        self.result_label.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        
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
        layout.add_widget(submit_btn)
        layout.add_widget(self.result_label)
        layout.add_widget(back_btn)
        
        self.add_widget(layout)
        self.current_answers = {}
    
    def load_quiz(self, quiz):
        self.questions_layout.clear_widgets()
        self.result_label.text = ""
        self.current_answers = {}
        app = App.get_running_app()
        
        try:
            response = requests.get(f"{app.api_url}/quizzes/{quiz['id']}", timeout=10)
            if response.status_code == 200:
                quiz_data = response.json()
                self.title_label.text = quiz_data["title"]
                
                for q in quiz_data["questions"]:
                    question_widget = QuestionWidget(q)
                    self.questions_layout.add_widget(question_widget)
                    self.current_answers[q["id"]] = question_widget
        except Exception as e:
            self.questions_layout.add_widget(
                Label(text=f"Error: {str(e)}", color=(1, 0.3, 0.3, 1))
            )
    
    def submit_answers(self, instance):
        app = App.get_running_app()
        answers = []
        
        for q_id, widget in self.current_answers.items():
            if widget.selected_answer:
                answers.append({
                    "question_id": q_id,
                    "answer": widget.selected_answer
                })
        
        if not answers:
            self.result_label.text = "Selecciona al menos una respuesta"
            self.result_label.color = (1, 0.3, 0.3, 1)
            return
        
        try:
            response = requests.post(
                f"{app.api_url}/quizzes/submit",
                json={
                    "quiz_id": app.current_quiz["id"],
                    "user_id": app.current_user["id"],
                    "answers": answers
                },
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                percentage = result["percentage"]
                emoji = "🏆" if percentage == 100 else "✅" if percentage >= 70 else "📚"
                self.result_label.text = f"{emoji} Puntuacion: {result['score']}/{result['total']}\nXP ganada: {result['xp_gained']}"
                self.result_label.color = (0.3, 1, 0.3, 1) if percentage >= 70 else (1, 0.8, 0.2, 1)
        except Exception as e:
            self.result_label.text = f"Error: {str(e)}"
            self.result_label.color = (1, 0.3, 0.3, 1)
    
    def go_back(self):
        self.manager.current = "quiz"

class QuestionWidget(BoxLayout):
    def __init__(self, question_data, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = dp(8)
        self.padding = dp(12)
        self.size_hint_y = None
        self.bind(minimum_height=self.setter("height"))
        self.selected_answer = None

        with self.canvas.before:
            Color(0.96, 0.96, 0.96, 1)
            self._bg_rect = RoundedRectangle(radius=[12])
        self.bind(pos=self._update_bg, size=self._update_bg)
        
        question_label = Label(
            text=question_data["question"],
            font_size=dp(16),
            bold=True,
            color=(0, 0, 0, 1),
            size_hint=(1, None),
            halign="left",
            valign="top"
        )
        question_label.bind(size=lambda inst, *_: setattr(inst, "text_size", (inst.width, None)))
        question_label.bind(texture_size=lambda inst, *_: setattr(inst, "height", inst.texture_size[1] + dp(8)))
        self.add_widget(question_label)
        
        options_layout = BoxLayout(orientation="vertical", spacing=dp(8), size_hint_y=None)
        options_layout.bind(minimum_height=options_layout.setter("height"))
        
        q_type = question_data.get("question_type", "multiple_choice")
        if q_type == "multiple_choice":
            options = question_data["options"]
            for key, value in options.items():
                if value is None:
                    continue
                btn = Button(
                    text=f"{key.upper()}) {value}",
                    font_size=dp(14),
                    size_hint=(1, None),
                    height=dp(40),
                    background_color=(0.94, 0.94, 0.94, 1),
                    color=(0.1, 0.1, 0.1, 1)
                )
                btn.bind(on_press=lambda x, k=key: self.select_answer(k, btn))
                options_layout.add_widget(btn)
        elif q_type == "fill_in_blank":
            self.text_input = TextInput(
                hint_text="Escribe tu respuesta aqui...",
                multiline=False,
                size_hint=(1, None),
                height=dp(40),
                font_size=dp(14)
            )
            self.text_input.bind(text=self.on_text_change)
            options_layout.add_widget(self.text_input)
        
        self.add_widget(options_layout)
    
    def _update_bg(self, *args):
        self._bg_rect.pos = self.pos
        self._bg_rect.size = self.size
    
    def on_text_change(self, instance, value):
        self.selected_answer = value.strip().lower()
    
    def select_answer(self, answer, btn):
        self.selected_answer = answer
        for child in self.children[0].children:
            if isinstance(child, Button):
                child.background_color = (0.3, 0.3, 0.4, 1)
        btn.background_color = (0.2, 0.6, 1, 1)
