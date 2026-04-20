"""
Script para poblar la base de datos con lecciones de aprendizaje
Estructura: 3 niveles x 6 módulos = 18 lecciones
"""

import os
import sys
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Lesson, LearningLevel

# Crear todas las tablas
Base.metadata.create_all(bind=engine)

LESSONS_DATA = [
    # ============ PRINCIPIANTE ============
    # Módulo 1: Inglés Técnico y de Especialidad
    {
        "title": "Vocabulario Técnico Básico",
        "content": """
        En esta lección aprendremos el vocabulario técnico fundamental para trabajar en IT:

        1. Hardware: processor, RAM, storage, motherboard, graphics card
        2. Software: application, operating system, database, server, client
        3. Networking: IP address, router, firewall, bandwidth, protocol
        4. Acciones: install, configure, debug, deploy, backup

        Actividad: Completa los espacios en blanco con el vocabulario correcto.
        """,
        "audio_url": "https://example.com/audio/vocab_basics.mp3",
        "category": "vocabulary",
        "level": LearningLevel.PRINCIPIANTE,
        "module": "Inglés Técnico y de Especialidad",
        "order": 1
    },
    {
        "title": "Frases Comunes en IT",
        "content": """
        Expresiones útiles para comunicación técnica:

        1. "Can you help me with...?" - Pedir ayuda
        2. "I'm having trouble with..." - Reportar un problema
        3. "Let me clarify..." - Aclarar algo
        4. "Could you repeat that?" - Pedir que repitan
        5. "This error means..." - Explicar un error

        Práctica: Usa estas frases en contextos reales de soporte técnico.
        """,
        "audio_url": "https://example.com/audio/common_phrases.mp3",
        "category": "phrases",
        "level": LearningLevel.PRINCIPIANTE,
        "module": "Inglés Técnico y de Especialidad",
        "order": 2
    },
    {
        "title": "Pronunciación Técnica",
        "content": """
        Pronunciación correcta de términos técnicos comunes:

        1. SQL /ˌes.kjuːˈɛl/ (no "sequel")
        2. API /ˌeɪ.piːˈaɪ/
        3. GUI /ˌdʒiː.juː.ˈaɪ/
        4. Cache /kæʃ/ (no "cash")
        5. Repository /rɪˈpɑːzɪtɔːri/

        Escucha el audio para practicar la pronunciación correcta.
        """,
        "audio_url": "https://example.com/audio/pronunciation.mp3",
        "category": "grammar",
        "level": LearningLevel.PRINCIPIANTE,
        "module": "Inglés Técnico y de Especialidad",
        "order": 3
    },

    # Módulo 2: Actividad Práctica
    {
        "title": "Ejercicios de Conversación Básica",
        "content": """
        Diálogos para practicar inglés técnico en contextos reales:

        Diálogo 1: Help Desk
        A: "Hello, what's the issue?"
        B: "I can't connect to the network"
        A: "Have you checked the cable?"
        B: "Yes, it's connected"

        Diálogo 2: Meeting
        A: "Let's discuss the deployment"
        B: "When is the deadline?"
        A: "Next Friday"

        Práctica: Repite los diálogos y grábate con la pronunciación correcta.
        """,
        "audio_url": "https://example.com/audio/conversation_basic.mp3",
        "category": "speaking",
        "level": LearningLevel.PRINCIPIANTE,
        "module": "Actividad Práctica",
        "order": 4
    },
    {
        "title": "Listening Comprehension - Nivel 1",
        "content": """
        Escucha el audio y responde las preguntas:

        Pregunta 1: ¿Cuál es el problema principal?
        a) Network connectivity
        b) Software installation
        c) Hardware failure

        Pregunta 2: ¿Cuál es la solución sugerida?
        a) Restart the system
        b) Check the internet connection
        c) Update the drivers

        Escucha atentamente el audio antes de responder.
        """,
        "audio_url": "https://example.com/audio/listening_1.mp3",
        "category": "listening",
        "level": LearningLevel.PRINCIPIANTE,
        "module": "Actividad Práctica",
        "order": 5
    },
    {
        "title": "Escritura de Emails Técnicos Simples",
        "content": """
        Elementos básicos de un email técnico:

        1. Subject: Claro y específico
           ✓ Server down - Production database
           ✗ Problem

        2. Greeting: Formal
           "Dear Support Team,"
           "Hello [Name],"

        3. Body: Conciso y técnico
           - Descripción del problema
           - Acciones ya intentadas
           - Información relevante

        4. Closing: profesional
           "Best regards,"
           "Thank you,"

        Ejercicio: Escribe un email reportando que no puedes acceder al servidor.
        """,
        "audio_url": "https://example.com/audio/email_basics.mp3",
        "category": "writing",
        "level": LearningLevel.PRINCIPIANTE,
        "module": "Actividad Práctica",
        "order": 6
    },

    # ============ INTERMEDIO ============
    # Módulo 1: Comunicación Profesional
    {
        "title": "Reuniones Profesionales Efectivas",
        "content": """
        Estructura de una reunión exitosa:

        1. Opening (5 min)
           - Greetings y agenda overview
           - "Let's start with..."

        2. Discussion (15-20 min)
           - Presentación de puntos
           - Preguntas y respuestas
           - "Does anyone have questions?"

        3. Action Items (5 min)
           - Resumen de decisiones
           - "To summarize..."
           - Asignación de responsabilidades

        4. Closing (2 min)
           - "Thank you all for..."
           - Confirmación de próxima reunión

        Práctica: Participa en una reunión simulada.
        """,
        "audio_url": "https://example.com/audio/meetings.mp3",
        "category": "communication",
        "level": LearningLevel.INTERMEDIO,
        "module": "Comunicación Profesional",
        "order": 7
    },
    {
        "title": "Presentaciones Técnicas",
        "content": """
        Cómo hacer una presentación técnica efectiva:

        1. Introduction (2 min)
           - Tu nombre y rol
           - Tema a presentar
           - Estructura de la presentación

        2. Main Content (10 min)
           - Explicación clara
           - Uso de ejemplos
           - Diagramas y visuales

        3. Conclusion (2 min)
           - Resumen de puntos clave
           - "Any questions?"
           - Contacto para seguimiento

        Lenguaje útil:
        - "This slide shows..."
        - "As you can see..."
        - "Let me break this down..."

        Ejercicio: Prepara una presentación de 5 minutos sobre tu proyecto.
        """,
        "audio_url": "https://example.com/audio/presentations.mp3",
        "category": "communication",
        "level": LearningLevel.INTERMEDIO,
        "module": "Comunicación Profesional",
        "order": 8
    },
    {
        "title": "Negociación Básica en Inglés",
        "content": """
        Técnicas de negociación en contexto profesional:

        1. Opening Position
           - "We're looking for..."
           - "Our expectation is..."

        2. Finding Common Ground
           - "We both agree that..."
           - "That's a fair point"

        3. Making Offers
           - "We could offer..."
           - "What if we..."

        4. Reaching Agreement
           - "I think we have a deal"
           - "Let's finalize this"

        Frases que DEBES evitar:
           ✗ "That's impossible"
           ✗ "Your idea won't work"
           ✓ "Let me consider that approach"

        Práctica: Negotiation role-play.
        """,
        "audio_url": "https://example.com/audio/negotiation.mp3",
        "category": "communication",
        "level": LearningLevel.INTERMEDIO,
        "module": "Comunicación Profesional",
        "order": 9
    },

    # Módulo 2: Inglés para TI/Soporte Técnico
    {
        "title": "Vocabulario Avanzado de IT",
        "content": """
        Términos técnicos especializados:

        1. DevOps: CI/CD pipeline, containerization, orchestration, deployment
        2. Cloud: VPC, instance, bucket, load balancer, scaling
        3. Database: query, index, transaction, replication, sharding
        4. Security: encryption, authentication, authorization, vulnerability
        5. Development: repository, commit, merge, pull request, code review

        Práctica: Crea frases usando este vocabulario en contextos reales.
        """,
        "audio_url": "https://example.com/audio/advanced_vocab_it.mp3",
        "category": "vocabulary",
        "level": LearningLevel.INTERMEDIO,
        "module": "Inglés para TI/Soporte Técnico",
        "order": 10
    },
    {
        "title": "Troubleshooting y Soporte Remoto",
        "content": """
        Cómo guiar a usuarios remotamente en inglés:

        1. Problem Identification
           - "Tell me what you see"
           - "When did this start?"
           - "Have you tried restarting?"

        2. Systematic Troubleshooting
           - "Let me check the logs"
           - "I see the error: [error code]"
           - "This usually means..."

        3. Solution Explanation
           - "You need to open..."
           - "Then click on..."
           - "Wait for it to complete"

        4. Verification
           - "Can you confirm it's working?"
           - "Do you see any errors?"
           - "Great! You're all set"

        Simulación: Ayuda a un usuario con un problema de conexión.
        """,
        "audio_url": "https://example.com/audio/troubleshooting.mp3",
        "category": "communication",
        "level": LearningLevel.INTERMEDIO,
        "module": "Inglés para TI/Soporte Técnico",
        "order": 11
    },
    {
        "title": "Lectura y Escritura de Documentación Técnica",
        "content": """
        Red Hat Enterprise Linux 9 Documentation:

        Secciones comunes:
        1. Overview/Introduction
           - Propósito del componente
           - Casos de uso

        2. Installation
           - Requisitos previos
           - Pasos de instalación
           - Troubleshooting installation

        3. Configuration
           - Archivos de configuración
           - Parámetros disponibles
           - Ejemplos

        4. Administration
           - Operaciones comunes
           - Monitoreo
           - Performance tuning

        Ejercicio: Lee la documentación oficial y crea tu propia guía.
        """,
        "audio_url": "https://example.com/audio/documentation_reading.mp3",
        "category": "reading",
        "level": LearningLevel.INTERMEDIO,
        "module": "Inglés para TI/Soporte Técnico",
        "order": 12
    },

    # ============ AVANZADO ============
    # Módulo 1: Habilidades Interpersonales
    {
        "title": "Liderazgo en Equipos Técnicos",
        "content": """
        Habilidades de liderazgo en contexto técnico:

        1. Vision Communication
           - Articular una visión clara
           - "Our goal is to..."
           - "By Q3, we will..."

        2. Team Motivation
           - Reconocer logros
           - "Great job on the deployment!"
           - "Your contribution was crucial"

        3. Conflict Resolution
           - Escuchar activamente
           - "I understand your concern"
           - Buscar soluciones ganar-ganar

        4. Mentoring
           - Proporcionar feedback constructivo
           - "Here's what went well... and here's an area for improvement"
           - Crear oportunidades de aprendizaje

        Estudio de caso: Manejo de un conflicto en un equipo DevOps.
        """,
        "audio_url": "https://example.com/audio/leadership.mp3",
        "category": "communication",
        "level": LearningLevel.AVANZADO,
        "module": "Habilidades Interpersonales",
        "order": 13
    },
    {
        "title": "Negociación Avanzada",
        "content": """
        Técnicas avanzadas de negociación:

        1. ZOPA (Zone of Possible Agreement)
           - Entender tu BATNA (Best Alternative to Negotiated Agreement)
           - Identificar el rango de aceptación
           - "If we can't reach an agreement, both of us will..."

        2. Strategic Concessions
           - Ceder en áreas menos importantes
           - "We can be flexible on timeline if..."
           - "What if we approach this differently..."

        3. Multi-Issue Negotiation
           - Negociar múltiples variables
           - Trade-offs
           - "We'd be willing to adjust X if you adjust Y"

        4. Long-term Relationships
           - Crear valor duradero
           - "This partnership will benefit both of us because..."
           - Seguimiento post-negociación

        Simulación: Negociación de contrato SLA con proveedor.
        """,
        "audio_url": "https://example.com/audio/advanced_negotiation.mp3",
        "category": "communication",
        "level": LearningLevel.AVANZADO,
        "module": "Habilidades Interpersonales",
        "order": 14
    },
    {
        "title": "Feedback y Desarrollo Profesional",
        "content": """
        Dar y recibir feedback efectivamente:

        1. Feedback Positivo
           - Ser específico
           - "I noticed you handled the incident response very efficiently"
           - Impacto en el negocio

        2. Feedback Constructivo (Situación-Comportamiento-Impacto)
           - "During the meeting, when you interrupted..."
           - "It gave the impression that..."
           - "Next time, try..."

        3. Recibir Feedback
           - "Thank you for that feedback"
           - "Can you give me more context?"
           - Reflexionar ANTES de responder

        4. Development Conversation
           - Discutir crecimiento profesional
           - "What skills do you want to develop?"
           - "Here's how we can help..."

        Práctica: Role-play de feedback session.
        """,
        "audio_url": "https://example.com/audio/feedback_development.mp3",
        "category": "communication",
        "level": LearningLevel.AVANZADO,
        "module": "Habilidades Interpersonales",
        "order": 15
    },

    # Módulo 2: Presentaciones y Reuniones
    {
        "title": "Presentaciones Públicas Avanzadas",
        "content": """
        Técnicas para presentaciones de alto impacto:

        1. Storytelling Técnico
           - Conectar con la audiencia
           - "Let me tell you a story about..."
           - Estructura clásica: Problema → Solución → Resultado

        2. Manejo de Audiencias Variadas
           - Técnicos vs. No-técnicos
           - Adaptar el lenguaje
           - "For those less familiar with technology..."

        3. Presentaciones Remotas
           - Mantener la atención
           - Uso efectivo de cámara
           - Manejo del chat y Q&A

        4. Manejo de Preguntas Desafiantes
           - "That's an excellent question"
           - "I don't have that data right now, but..."
           - No entrar en defensiva

        Ejercicio: Presentación sobre arquitectura de sistemas a ejecutivos.
        """,
        "audio_url": "https://example.com/audio/advanced_presentations.mp3",
        "category": "communication",
        "level": LearningLevel.AVANZADO,
        "module": "Presentaciones y Reuniones",
        "order": 16
    },
    {
        "title": "Facilitación de Reuniones Ejecutivas",
        "content": """
        Conducir reuniones de alto nivel efectivamente:

        1. Pre-Meeting Preparation
           - Agenda clara y compartida
           - Material de referencia
           - Confirmación de asistencia

        2. Managing Time Effectively
           - Respetar horarios
           - "We have 5 minutes left for this topic"
           - Aparcar temas para later

        3. Ensuring Participation
           - "What's your perspective, [Name]?"
           - Balancear el habla
           - Silenciar voz dominante con diplomacia

        4. Decision Making
           - Claridad en las decisiones tomadas
           - "So we've decided to..."
           - Documentar responsables y deadlines

        5. Follow-up
           - Acta de reunión
           - Recordatorios de action items
           - "Let's reconvene next week"

        Simulación: Reunión de revisión trimestral.
        """,
        "audio_url": "https://example.com/audio/executive_meetings.mp3",
        "category": "communication",
        "level": LearningLevel.AVANZADO,
        "module": "Presentaciones y Reuniones",
        "order": 17
    },
    {
        "title": "Comunicación en Crisis",
        "content": """
        Comunicación efectiva durante incidents críticos:

        1. Immediate Response (Primeros 5 minutos)
           - Confirmación del problema
           - Escalation si es necesario
           - "We are aware of the issue"

        2. Initial Communication
           - Informar a stakeholders
           - Honestidad sobre el impacto
           - Tiempo estimado de resolución

        3. Status Updates
           - Regularidad (cada 15-30 min durante incident)
           - Progreso realizado
           - No hacer promesas que no puedas cumplir

        4. Resolution
           - Explicación clara de la causa
           - Acciones preventivas
           - Agradecimiento por la paciencia

        5. Post-Incident
           - Root cause analysis
           - Documentación
           - Mejoras implementadas

        Caso real: Outage de 2 horas en producción.
        """,
        "audio_url": "https://example.com/audio/crisis_communication.mp3",
        "category": "communication",
        "level": LearningLevel.AVANZADO,
        "module": "Presentaciones y Reuniones",
        "order": 18
    },
]

def create_lessons():
    """Create or recreate all tables and populate with lesson data"""
    # Drop all tables first and recreate from models
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # Insert new lessons
        for lesson_data in LESSONS_DATA:
            lesson = Lesson(**lesson_data)
            db.add(lesson)

        db.commit()
        print("OK: 18 lecciones creadas exitosamente!")

    except Exception as e:
        db.rollback()
        print(f"ERROR al crear lecciones: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    create_lessons()
