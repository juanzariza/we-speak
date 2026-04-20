import os
import random
import httpx
from dotenv import load_dotenv

load_dotenv()

class EducationalChatBot:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = "gpt-3.5-turbo"
        self.api_url = "https://api.openai.com/v1/chat/completions"

        self.system_message = {
            "role": "system",
            "content": (
                "Eres BOTY, un asistente virtual educativo de la app WE SPEAK. "
                "Ayudas a los estudiantes a practicar inglés. Eres paciente y alientas a los usuarios. "
                "Explicas conceptos de inglés de manera clara. Das retroalimentación positiva. "
                "Si no sabes algo, lo admites honestamente. Motivas a los usuarios a seguir practicando."
            )
        }
        self.sessions = {}

        if not self.api_key:
            print("ADVERTENCIA: OPENAI_API_KEY no configurada. El chatbot funcionará en modo simulación.")
            self.client = None
        else:
            self.client = httpx.Client(timeout=30.0, headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            })

    def get_response(self, user_id: int, user_message: str) -> str:
        if user_id not in self.sessions:
            self.reset_session(user_id)

        self.sessions[user_id].append({"role": "user", "content": user_message})

        if not self.client:
            responses = [
                "¡Hola! Estoy aquí para ayudarte con tus lecciones de inglés. ¿Qué te gustaría practicar hoy?",
                "¡Excelente pregunta! En inglés se dice 'Hello, how are you?' para saludar.",
                "¡Muy bien! Sigue practicando. ¿Quieres que te explique alguna regla gramatical?",
                "¡Genial! Recuerda que la práctica hace al maestro. ¿Qué más quieres aprender?",
                "¡Perfecto! Estoy orgulloso de tu progreso. ¿Necesitas ayuda con vocabulario?"
            ]
            return random.choice(responses)

        try:
            payload = {
                "model": self.model,
                "messages": self.sessions[user_id],
                "temperature": 0.7,
                "max_tokens": 250,
            }
            response = self.client.post(self.api_url, json=payload)
            response.raise_for_status()
            data = response.json()
            assistant_message = data["choices"][0]["message"]["content"].strip()
            self.sessions[user_id].append({"role": "assistant", "content": assistant_message})
            return assistant_message
        except Exception as e:
            print(f"[chatbot] Error OpenAI: {e}")
            return "Lo siento, BOTY tiene problemas técnicos. Intenta de nuevo más tarde."

    def reset_session(self, user_id: int):
        self.sessions[user_id] = [self.system_message.copy()]

chatbot = EducationalChatBot()
