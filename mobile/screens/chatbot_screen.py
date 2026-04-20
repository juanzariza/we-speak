from .base_screen import BaseScreen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from kivy.clock import Clock
import threading
import requests
from kivy.app import App
import os

class ChatbotScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation="vertical", padding=dp(10), spacing=dp(5))
        
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        icon_dir = os.path.join(base_dir, "iconos")

        header = BoxLayout(orientation="horizontal", size_hint=(1, 0.1), spacing=dp(10))
        header_icon = Image(
            source=os.path.join(icon_dir, "icono_boty.png"),
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(None, 1),
            width=dp(60)
        )
        title = Label(
            text="ASISTENTE IA",
            font_size=dp(20),
            bold=True,
            color=(0, 0, 0, 1),
            halign="left",
            valign="middle"
        )
        title.bind(size=lambda inst, *_: setattr(inst, "text_size", inst.size))
        header.add_widget(header_icon)
        header.add_widget(title)

        self.scroll_view = ScrollView(size_hint=(1, 0.75))
        self.chat_layout = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=dp(5),
            spacing=dp(8)
        )
        self.chat_layout.bind(minimum_height=self.chat_layout.setter("height"))
        self.scroll_view.add_widget(self.chat_layout)
        
        input_layout = BoxLayout(size_hint=(1, 0.12), spacing=dp(5))
        self.message_input = TextInput(
            hint_text="Escribe tu pregunta...",
            multiline=False,
            size_hint=(0.75, 1),
            font_size=dp(14)
        )
        self.message_input.bind(on_text_validate=self.send_message)
        
        send_btn = Button(
            text="ENVIAR",
            font_size=dp(16),
            size_hint=(0.25, 1),
            background_color=(0.6, 0.95, 0.65, 1),
            color=(1, 1, 1, 1)
        )
        send_btn.bind(on_press=self.send_message)
        
        input_layout.add_widget(self.message_input)
        input_layout.add_widget(send_btn)
        
        back_btn = Button(
            text="VOLVER",
            font_size=dp(14),
            size_hint=(1, 0.08),
            background_color=(0.94, 0.94, 0.94, 1),
            color=(0.1, 0.1, 0.1, 1)
        )
        back_btn.bind(on_press=lambda x: self.go_back())
        
        layout.add_widget(header)
        layout.add_widget(self.scroll_view)
        layout.add_widget(input_layout)
        layout.add_widget(back_btn)
        
        self.add_widget(layout)
    
    def on_enter(self):
        if len(self.chat_layout.children) == 0:
            self.add_message("¡Hola! Soy tu asistente virtual. ¿En que puedo ayudarte hoy?", is_user=False)
    
    def add_message(self, text, is_user=True):
        message = ChatMessage(text=text, is_user=is_user)
        self.chat_layout.add_widget(message)
        Clock.schedule_once(lambda dt: self.scroll_to_bottom(), 0.1)
    
    def scroll_to_bottom(self):
        self.scroll_view.scroll_y = 0
    
    def send_message(self, instance=None):
        text = self.message_input.text.strip()
        if not text:
            return
        
        self.message_input.text = ""
        self.add_message(text, is_user=True)
        
        thread = threading.Thread(target=self._get_response, args=(text,))
        thread.start()
    
    def _get_response(self, text):
        app = App.get_running_app()
        try:
            response = requests.post(
                f"{app.api_url}/chat",
                json={"message": text, "user_id": app.current_user["id"]},
                timeout=30
            )
            if response.status_code == 200:
                data = response.json()
                Clock.schedule_once(
                    lambda dt: self.add_message(data["response"], is_user=False)
                )
            else:
                Clock.schedule_once(
                    lambda dt: self.add_message("Lo siento, hubo un error. Intenta de nuevo.", is_user=False)
                )
        except Exception as e:
            Clock.schedule_once(
                lambda dt: self.add_message(f"Error de conexion: {str(e)}", is_user=False)
            )
    
    def go_back(self):
        self.manager.current = "home"

class ChatMessage(BoxLayout):
    def __init__(self, text, is_user=True, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.size_hint_y = None
        self.padding = dp(8)
        self.size_hint_x = 0.85
        self.bind(minimum_height=self.setter("height"))
        
        if is_user:
            self.pos_hint = {"right": 1}
            bg_color = [0.2, 0.5, 0.9, 1]
        else:
            self.pos_hint = {"x": 0}
            bg_color = [0.25, 0.25, 0.3, 1]
        
        with self.canvas.before:
            from kivy.graphics import Color, RoundedRectangle
            Color(*bg_color)
            self.rect = RoundedRectangle(
                size=self.size,
                pos=self.pos,
                radius=[dp(12)]
            )
        
        self.bind(size=self._update_rect, pos=self._update_rect)
        
        label = Label(
            text=text,
            size_hint_y=None,
            halign="left",
            valign="middle",
            padding=(dp(8), dp(8)),
            font_size=dp(14)
        )
        label.bind(texture_size=label.setter("size"))
        label.bind(width=lambda *x: label.setter("text_size")(label, (label.width, None)))
        self.add_widget(label)
    
    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
