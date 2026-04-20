# 📝 Quizzes y Evaluaciones - Descripción Completa

## Resumen
Se agregaron **6 quizzes/evaluaciones** con un total de **26 preguntas** distribuidas en diferentes tipos y niveles de dificultad.

---

## 📋 Estructura de Quizzes

### Quiz 1: Vocabulario Técnico Básico
**Nivel:** Principiante  
**Preguntas:** 4  
**Conector a Lección:** Lección 1 - Vocabulario Técnico Básico

**Contenido:**
1. ¿Qué significa RAM? (multiple choice)
2. ¿Cuál es la función principal del CPU? (multiple choice)
3. ¿Qué es una 'API'? (multiple choice)
4. El lenguaje _____ es muy popular para desarrollo web (fill in blank - Python)

**Propósito:** Validar conocimiento de conceptos técnicos fundamentales

---

### Quiz 2: Frases Técnicas en English
**Nivel:** Principiante  
**Preguntas:** 4  
**Conector a Lección:** Lección 2 - Frases Comunes en IT

**Contenido:**
1. How do you ask for help? (multiple choice)
2. What's the correct way to report a bug? (multiple choice)
3. Could you _____ that? (fill in blank - repeat)
4. How do you clarify something? (multiple choice)

**Propósito:** Evaluar habilidades de comunicación técnica en inglés

---

### Evaluación 1: Principiante - Parte 1
**Nivel:** Principiante  
**Preguntas:** 4  
**Conector a Lección:** Lección 3 - Pronunciación Técnica

**Contenido:**
1. I'm having trouble _____ the system (fill in blank - connecting)
2. ¿Cuál es el error más común en programación? (multiple choice)
3. El proceso de encontrar errores se llama _____ (fill in blank - debugging)
4. ¿Cómo describes un problema profesionalmente? (multiple choice)

**Propósito:** Evaluación integrada del nivel Principiante

---

### Quiz 3: Comunicación Profesional
**Nivel:** Intermedio  
**Preguntas:** 4  
**Conector a Lección:** Lección 7 - Reuniones Profesionales Efectivas

**Contenido:**
1. ¿Cuánto tiempo debería tomar la introducción en una reunión? (multiple choice)
2. ¿Cuál es el orden correcto de una reunión? (multiple choice)
3. Al final de una reunión dices: 'To _____, we have decided...' (fill in blank - summarize)
4. ¿Qué NO debes hacer en una presentación? (multiple choice)

**Propósito:** Validar competencias en comunicación profesional

---

### Quiz 4: Inglés para IT/Soporte
**Nivel:** Intermedio  
**Preguntas:** 4  
**Conector a Lección:** Lección 10 - Vocabulario Avanzado de IT

**Contenido:**
1. ¿Qué términos son parte de DevOps? (multiple choice)
2. ¿Cómo explicas un error técnico de forma clara? (multiple choice)
3. El proceso de transformar aplicaciones en _____ (fill in blank - containers)
4. ¿Cuál es el primer paso en troubleshooting remoto? (multiple choice)

**Propósito:** Evaluar conocimientos técnicos avanzados en inglés

---

### EXAMEN FINAL: Evaluación Completa
**Nivel:** Avanzado  
**Preguntas:** 6  
**Conector a Lección:** Lección 18 - Comunicación en Crisis

**Contenido:**
1. ¿Qué es lo más importante en liderazgo técnico? (multiple choice - 15 pts)
2. En una negociación, tu BATNA significa: (multiple choice - 15 pts)
3. El feedback constructivo debe ser: Situación, Comportamiento e _____ (fill in blank - impact - 15 pts)
4. ¿Cómo manejas preguntas difíciles en una presentación? (multiple choice - 15 pts)
5. Durante un incident de crisis, ¿cuál es tu comunicación? (multiple choice - 15 pts)
6. ¿Cuál es el objetivo principal de todas estas lecciones? (multiple choice - 10 pts)

**Propósito:** Evaluación final holística de todo el programa

---

## 🎯 Tipos de Preguntas

### Multiple Choice (18 preguntas)
- Selecciona la respuesta correcta entre 4 opciones (a, b, c, d)
- Puntos: 10-15 por pregunta
- Usado para evaluar: conocimiento, comprensión, aplicación

Ejemplo:
```
¿Qué significa RAM en computación?
a) Random Access Memory ✓
b) Rapid Application Module
c) Read Application Module
d) Regular Array Memory
```

### Fill in the Blank (8 preguntas)
- Completa la frase con la palabra correcta
- Puntos: 15 por pregunta
- Usado para evaluar: vocabulario, precisión

Ejemplo:
```
El lenguaje _____ es muy popular para desarrollo web.
Respuesta correcta: "python"
```

---

## 📊 Distribución por Nivel

| Nivel | Quizzes | Preguntas | Propósito |
|-------|---------|-----------|-----------|
| **Principiante** | 3 | 12 | Fundamentos de vocabulario y frases básicas |
| **Intermedio** | 2 | 8 | Comunicación profesional y IT avanzada |
| **Avanzado** | 1 | 6 | Evaluación final completa |

---

## 🎓 Sistema de Puntuación

- **Pregunta Multiple Choice:** 10 puntos (estándar) o 15 puntos (más difícil)
- **Pregunta Fill in Blank:** 15 puntos (requiere precisión)
- **Quiz completo:** Varía entre 40 y 90 puntos

### Cálculo de XP
- Porcentaje ≥ 70%: XP ganada basada en puntuación
- Logro "Quiz Perfecto" (100%): 100 XP bonus

---

## 🔗 Integración con Lecciones

Cada quiz está vinculado a una lección específica:

```
Lección 1 → Quiz 1: Vocabulario Técnico Básico
Lección 2 → Quiz 2: Frases Técnicas en English
Lección 3 → Evaluación 1: Principiante - Parte 1
...
Lección 18 → EXAMEN FINAL
```

---

## 💡 Características de Implementación

### En el Backend (main.py)
Endpoints existentes para quizzes:
- `GET /quizzes` - Lista todos los quizzes disponibles
- `GET /quizzes/{quiz_id}` - Obtiene detalles y preguntas del quiz
- `POST /quizzes/submit` - Envía respuestas y calcula puntuación

### En Mobile
- Pantalla de selección de quizzes
- Interfaz de respuesta con radio buttons y text input
- Visualización de resultados con XP ganada
- Indicador de desempeño (🏆 100%, ✅ 70%+, 📚 <70%)

---

## 🧪 Cómo Probar

1. **Inicia el backend:**
```bash
cd backend
venv_311\Scripts\python.exe main.py
```

2. **Inicia la app mobile:**
```bash
cd mobile
venv\Scripts\python.exe main.py
```

3. **Navega a la sección Quiz** en la app y selecciona cualquier quiz

4. **Responde las preguntas** y haz clic en "ENVIAR RESPUESTAS"

5. **Verifica la puntuación** y XP ganada

---

## 📝 Ejemplos de Preguntas

### Ejemplo 1: Vocabulario (Multiple Choice)
```
¿Qué es una 'API' en desarrollo?
a) Una interfaz de programación ✓
b) Una aplicación de prueba
c) Un protocolo de seguridad
d) Un tipo de base de datos
```

### Ejemplo 2: Comunicación (Fill in Blank)
```
Al final de una reunión dices: 'To _____, we have decided to...'
Respuesta: "summarize"
```

### Ejemplo 3: Conocimiento Técnico (Multiple Choice)
```
¿Cuál es el primer paso en troubleshooting remoto?
a) Reiniciar el sistema
b) Entender exactamente qué no está funcionando ✓
c) Eliminar archivos temporales
d) Llamar a un ingeniero
```

---

## 🚀 Próximas Mejoras Sugeridas

1. **Agregar más quizzes temáticos** (ej: por lección adicional)
2. **Crear modos de dificultad** (fácil, normal, experto)
3. **Agregar visuales** (diagramas, imágenes en preguntas)
4. **Sistema de badges** (completar todos los quizzes, etc.)
5. **Quizzes temporales** (retos semanales, especiales, etc.)
6. **Análisis de progreso** (ver historico de resultados)
7. **Competencia social** (leaderboard de puntuaciones)

---

## 📂 Archivos Afectados

- **backend/create_quizzes_seed.py** - Script NUEVO que crea los 6 quizzes
- **backend/models.py** - Ya contiene Quiz y QuizQuestion models
- **backend/main.py** - Ya contiene endpoints para quizzes
- **mobile/screens/quiz_screen.py** - Interfaz para mostrar quizzes

---

**Estado:** ✅ 6 quizzes con 26 preguntas listos para usar

Para ejecutar el script de creación nuevamente:
```bash
cd backend
venv_311\Scripts\python.exe create_quizzes_seed.py
```
