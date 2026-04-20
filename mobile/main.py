import os
import sys

try:
    from kivy.app import App
    from kivy.lang import Builder
    from kivy.uix.screenmanager import ScreenManager, SlideTransition
    from kivy.core.window import Window
    from kivy.storage.jsonstore import JsonStore
except ModuleNotFoundError as exc:
    print("Error: falta una dependencia necesaria para ejecutar la app móvil.")
    print("Asegúrate de activar el entorno virtual correcto y ejecutar:")
    print("    pip install -r requirements.txt")
    print(f"Detalle: {exc}")
    input("Presiona Enter para cerrar...")
    raise

Window.size = (360, 640)
Window.clearcolor = (1, 1, 1, 1) # Fondo blanco global

# Definir estilos globales de botones
Builder.load_string("""
<Button>:
    background_normal: ''
    background_color: (0.6, 0.95, 0.65, 1)
    color: (1, 1, 1, 1)
    font_size: '16sp'
    bold: True

<SecondaryButton@Button>:
    background_normal: ''
    background_color: (0.94, 0.94, 0.94, 1)
    color: (0.1, 0.1, 0.1, 1)
""")

try:
    from screens.welcome_screen import WelcomeScreen
    from screens.login_screen import LoginScreen
    from screens.register_screen import RegisterScreen
    from screens.recovery_screen import RecoveryScreen
    from screens.home_screen import HomeScreen
    from screens.lessons_screen import LessonsScreen, LessonDetailScreen
    from screens.quiz_screen import QuizScreen, QuizResultScreen
    from screens.profile_screen import ProfileScreen
    from screens.chatbot_screen import ChatbotScreen
    from screens.speaking_labs_screen import SpeakingLabsScreen
    from screens.admin_dashboard_screen import AdminDashboardScreen
except ImportError:
    sys.path.insert(0, os.path.dirname(__file__))
    from screens.welcome_screen import WelcomeScreen
    from screens.login_screen import LoginScreen
    from screens.register_screen import RegisterScreen
    from screens.recovery_screen import RecoveryScreen
    from screens.home_screen import HomeScreen
    from screens.lessons_screen import LessonsScreen, LessonDetailScreen
    from screens.quiz_screen import QuizScreen, QuizResultScreen
    from screens.profile_screen import ProfileScreen
    from screens.chatbot_screen import ChatbotScreen
    from screens.speaking_labs_screen import SpeakingLabsScreen
    from screens.admin_dashboard_screen import AdminDashboardScreen

class EducationalApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.store = JsonStore('user_data.json')
        self.current_user = None
        self.api_url = os.getenv('API_URL', 'http://127.0.0.1:8000')
        self.access_token = None
        self.current_lesson = None
        self.current_quiz = None
    
    def build(self):
        self.title = "WE SPEAK"
        
        sm = ScreenManager(transition=SlideTransition())
        
        sm.add_widget(WelcomeScreen(name="welcome"))
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(RegisterScreen(name="register"))
        sm.add_widget(RecoveryScreen(name="recovery"))
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(SpeakingLabsScreen(name="speaking_labs"))
        sm.add_widget(LessonsScreen(name="lessons"))
        sm.add_widget(LessonDetailScreen(name="lesson_detail"))
        sm.add_widget(QuizScreen(name="quiz"))
        sm.add_widget(QuizResultScreen(name="quiz_result"))
        sm.add_widget(ProfileScreen(name="profile"))
        sm.add_widget(ChatbotScreen(name="chatbot"))
        sm.add_widget(AdminDashboardScreen(name="admin_dashboard"))
        sm.current = "welcome"
        
        return sm
    
    def set_user(self, user_data, token):
        self.current_user = user_data
        self.access_token = token
        self.store.put('user', user_data=user_data, token=token)
    
    def logout(self):
        self.current_user = None
        self.access_token = None
        if self.store.exists('user'):
            self.store.delete('user')
            
    def on_start(self):
        try:
            if self.store.exists('user'):
                stored_data = self.store.get('user')
                user_data = stored_data.get('user_data')
                token = stored_data.get('token')
                if user_data and token:
                    # Mantener siempre la pantalla de bienvenida al iniciar.
                    # Borrar sesión guardada para evitar saltar directo a Home.
                    self.store.delete('user')
                else:
                    self.store.delete('user')
        except Exception as e:
            print(f"[on_start] Error al restaurar sesión: {e}")
            try:
                if self.store.exists('user'):
                    self.store.delete('user')
            except Exception:
                pass

if __name__ == "__main__":
    EducationalApp().run()
