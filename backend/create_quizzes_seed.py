"""
Script para poblar la base de datos con quizzes y preguntas
5 evaluaciones principales + 1 examen final
"""

from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Quiz, QuizQuestion, Lesson

# Crear todas las tablas si no existen
Base.metadata.create_all(bind=engine)

QUIZZES_DATA = [
    {
        "title": "Quiz 1: Vocabulario Técnico Básico",
        "lesson_id": 1,  # Primera lección de Principiante
        "questions": [
            {
                "question_type": "multiple_choice",
                "question": "¿Qué significa RAM en computación?",
                "option_a": "Random Access Memory",
                "option_b": "Rapid Application Module",
                "option_c": "Read Application Module",
                "option_d": "Regular Array Memory",
                "correct_answer": "a",
                "points": 10
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Cuál es la función principal del CPU?",
                "option_a": "Almacenar datos",
                "option_b": "Procesar instrucciones",
                "option_c": "Mostrar pantalla",
                "option_d": "Conectar a internet",
                "correct_answer": "b",
                "points": 10
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Qué es una 'API' en desarrollo?",
                "option_a": "Una interfaz de programación",
                "option_b": "Una aplicación de prueba",
                "option_c": "Un protocolo de seguridad",
                "option_d": "Un tipo de base de datos",
                "correct_answer": "a",
                "points": 10
            },
            {
                "question_type": "fill_in_blank",
                "question": "El lenguaje _____ es muy popular para desarrollo web.",
                "option_a": "",
                "option_b": "",
                "option_c": "",
                "option_d": "",
                "correct_answer": "python",
                "points": 15
            }
        ]
    },
    {
        "title": "Quiz 2: Frases Técnicas en English",
        "lesson_id": 2,  # Segunda lección de Principiante
        "questions": [
            {
                "question_type": "multiple_choice",
                "question": "How do you ask for help in technical support?",
                "option_a": "I don't understand nothing",
                "option_b": "Can you help me with this issue?",
                "option_c": "This is wrong, fix it",
                "option_d": "I'm very confused about that",
                "correct_answer": "b",
                "points": 10
            },
            {
                "question_type": "multiple_choice",
                "question": "What's the correct way to report a bug?",
                "option_a": "The system is broken",
                "option_b": "I found an error in the login module when entering invalid credentials",
                "option_c": "Something doesn't work",
                "option_d": "This app is bad",
                "correct_answer": "b",
                "points": 10
            },
            {
                "question_type": "fill_in_blank",
                "question": "Could you _____ that, please? (pedir que repitan)",
                "option_a": "",
                "option_b": "",
                "option_c": "",
                "option_d": "",
                "correct_answer": "repeat",
                "points": 15
            },
            {
                "question_type": "multiple_choice",
                "question": "How do you clarify something you said?",
                "option_a": "You didn't understand me",
                "option_b": "Let me clarify what I meant",
                "option_c": "That's not what I said",
                "option_d": "You're wrong about that",
                "correct_answer": "b",
                "points": 10
            }
        ]
    },
    {
        "title": "Evaluación 1: Principiante - Parte 1",
        "lesson_id": 3,  # Tercera lección de Principiante
        "questions": [
            {
                "question_type": "multiple_choice",
                "question": "Completa: 'I'm having trouble _____ the system'",
                "option_a": "to connect",
                "option_b": "connecting",
                "option_c": "connect",
                "option_d": "connected",
                "correct_answer": "b",
                "points": 10
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Cuál es el error más común en programación?",
                "option_a": "Syntax Error",
                "option_b": "Logic Error",
                "option_c": "Runtime Error",
                "option_d": "Todas las anteriores son comunes",
                "correct_answer": "d",
                "points": 10
            },
            {
                "question_type": "fill_in_blank",
                "question": "El proceso de encontrar y corregir errores se llama _____.",
                "option_a": "",
                "option_b": "",
                "option_c": "",
                "option_d": "",
                "correct_answer": "debugging",
                "points": 15
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Cómo describes un problema de forma profesional?",
                "option_a": "Dice que no funciona",
                "option_b": "Describes: qué intentaste, qué pasó, qué esperabas",
                "option_c": "Solo dices cómo te sientes",
                "option_d": "Pides que alguien lo arregle",
                "correct_answer": "b",
                "points": 10
            }
        ]
    },
    {
        "title": "Quiz 3: Comunicación Profesional",
        "lesson_id": 7,  # Primera lección de Intermedio
        "questions": [
            {
                "question_type": "multiple_choice",
                "question": "En una reunión profesional, ¿cuánto tiempo debería tomar la introducción?",
                "option_a": "1-2 minutos",
                "option_b": "5-10 minutos",
                "option_c": "15-20 minutos",
                "option_d": "30 minutos",
                "correct_answer": "a",
                "points": 10
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Cuál es el orden correcto de una reunión productiva?",
                "option_a": "Despedida → Discusión → Apertura → Acciones",
                "option_b": "Apertura → Discusión → Acciones → Despedida",
                "option_c": "Discusión → Apertura → Despedida → Acciones",
                "option_d": "Acciones → Apertura → Discusión → Despedida",
                "correct_answer": "b",
                "points": 10
            },
            {
                "question_type": "fill_in_blank",
                "question": "Al final de una reunión dices: 'To _____, we have decided to...'",
                "option_a": "",
                "option_b": "",
                "option_c": "",
                "option_d": "",
                "correct_answer": "summarize",
                "points": 15
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Qué NO debes hacer en una presentación?",
                "option_a": "Preparar visualmente bien",
                "option_b": "Leer todo de un papel palabra por palabra",
                "option_c": "Practicar antes",
                "option_d": "Hacer contacto visual",
                "correct_answer": "b",
                "points": 10
            }
        ]
    },
    {
        "title": "Quiz 4: Inglés para IT/Soporte",
        "lesson_id": 10,  # Primera lección de IT en Intermedio
        "questions": [
            {
                "question_type": "multiple_choice",
                "question": "¿Qué términos son parte de DevOps? (Selecciona la menos precisa)",
                "option_a": "CI/CD pipeline",
                "option_b": "Containerization",
                "option_c": "Coloring and Design",
                "option_d": "Orchestration",
                "correct_answer": "c",
                "points": 10
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Cómo explicas un error a un usuario de forma técnica pero clara?",
                "option_a": "Error: 0x80004005 en módulo_sistema",
                "option_b": "Something went wrong, try again",
                "option_c": "The authentication service is temporarily unavailable. Please try again in a few moments.",
                "option_d": "The system crashed",
                "correct_answer": "c",
                "points": 15
            },
            {
                "question_type": "fill_in_blank",
                "question": "El proceso de transformar aplicaciones en ___ mejora la escalabilidad.",
                "option_a": "",
                "option_b": "",
                "option_c": "",
                "option_d": "",
                "correct_answer": "containers",
                "points": 15
            },
            {
                "question_type": "multiple_choice",
                "question": "En troubleshooting remoto, ¿cuál es el primer paso?",
                "option_a": "Reiniciar el sistema",
                "option_b": "Entender exactamente qué no está funcionando",
                "option_c": "Eliminar archivos temporales",
                "option_d": "Llamar a un ingeniero",
                "correct_answer": "b",
                "points": 10
            }
        ]
    },
    {
        "title": "EXAMEN FINAL: Evaluación Completa",
        "lesson_id": 18,  # Última lección (Avanzado)
        "questions": [
            {
                "question_type": "multiple_choice",
                "question": "¿Qué es lo más importante en liderazgo técnico?",
                "option_a": "Tomar todas las decisiones",
                "option_b": "Comunicar visión clara y empoderar al equipo",
                "option_c": "Saber más que todos",
                "option_d": "Trabajar más horas que el equipo",
                "correct_answer": "b",
                "points": 15
            },
            {
                "question_type": "multiple_choice",
                "question": "En una negociación, tu BATNA significa:",
                "option_a": "Best Agreement To Negotiate Amicably",
                "option_b": "Best Alternative To Negotiated Agreement",
                "option_c": "Basic Agreement Terms and Negotiations",
                "option_d": "Bilateral Agreement Negotiation Terms",
                "correct_answer": "b",
                "points": 15
            },
            {
                "question_type": "fill_in_blank",
                "question": "El feedback constructivo debe ser: Situación, Comportamiento e _____.",
                "option_a": "",
                "option_b": "",
                "option_c": "",
                "option_d": "",
                "correct_answer": "impact",
                "points": 15
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Cómo manejas preguntas difíciles en una presentación ejecutiva?",
                "option_a": "Evitas responder",
                "option_b": "Pides contexto y respondes después",
                "option_c": "Dices que no sabes y continúas",
                "option_d": "Interrumpes la pregunta",
                "correct_answer": "b",
                "points": 15
            },
            {
                "question_type": "multiple_choice",
                "question": "Durante un incident de crisis, ¿cuál es tu comunicación?",
                "option_a": "Esperas resuelto antes de informar",
                "option_b": "Updates regulares, honestos, y tiempos estimados",
                "option_c": "Updates solo si lo piden",
                "option_d": "No comunicas hasta estar completamente seguro",
                "correct_answer": "b",
                "points": 15
            },
            {
                "question_type": "multiple_choice",
                "question": "¿Cuál es el objetivo principal de todas estas lecciones?",
                "option_a": "Pasar un examen",
                "option_b": "Comunicar efectivamente en contextos técnicos en inglés",
                "option_c": "Memorizar definiciones",
                "option_d": "Trabajar más rápido",
                "correct_answer": "b",
                "points": 10
            }
        ]
    }
]

def create_quizzes():
    """Create quizzes with their questions"""
    db = SessionLocal()
    try:
        # Delete existing quizzes (optional)
        db.query(Quiz).delete()
        db.query(QuizQuestion).delete()
        db.commit()

        total_questions = 0
        # Create new quizzes
        for quiz_data in QUIZZES_DATA:
            questions_data = quiz_data.pop("questions")
            total_questions += len(questions_data)

            quiz = Quiz(
                title=quiz_data["title"],
                lesson_id=quiz_data["lesson_id"]
            )
            db.add(quiz)
            db.flush()  # Get the quiz ID

            # Add questions to this quiz
            for question_data in questions_data:
                question = QuizQuestion(
                    quiz_id=quiz.id,
                    **question_data
                )
                db.add(question)

        db.commit()
        print(f"OK: {len(QUIZZES_DATA)} quizzes creados con {total_questions} preguntas!")

    except Exception as e:
        db.rollback()
        print(f"ERROR al crear quizzes: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    create_quizzes()
