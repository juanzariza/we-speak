import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { authService } from '../services/authService';
import '../styles/Dashboard.css';

export function TeacherDashboard() {
  const navigate = useNavigate();
  const { user, token, logout } = useAuth();
  const [comment, setComment] = useState('');
  const [feedbackMessage, setFeedbackMessage] = useState(null);
  const [sending, setSending] = useState(false);

  const handleSubmitFeedback = async (e) => {
    e.preventDefault();
    if (!comment.trim()) {
      setFeedbackMessage({ text: 'Escribe tu sugerencia antes de enviar.', type: 'error' });
      return;
    }

    setSending(true);
    try {
      await authService.submitFeedback(token, comment.trim());
      setFeedbackMessage({ text: '✅ Gracias por tu comentario', type: 'success' });
      setComment('');
    } catch (error) {
      setFeedbackMessage({ text: '❌ Error al enviar comentario: ' + error.message, type: 'error' });
    } finally {
      setSending(false);
    }
  };

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <div className="header-left">
          <h1>👨‍🏫 Panel de Profesor</h1>
          <p>Hola, {user?.full_name}</p>
        </div>
        <div className="header-right">
          <span className="role-badge teacher">Profesor</span>
          <button onClick={() => {
            logout();
            navigate('/login');
          }} className="logout-btn">
            Cerrar Sesión
          </button>
        </div>
      </header>

      <main className="dashboard-content">
        {feedbackMessage && (
          <div className={`message ${feedbackMessage.type}`}>
            {feedbackMessage.text}
          </div>
        )}

        <div className="card">
          <h2>📘 Mis Cursos</h2>
          <div className="feature-placeholder">
            <p>Próximamente: Gestión de cursos y estudiantes</p>
          </div>
        </div>

        <div className="card">
          <h2>📊 Estadísticas</h2>
          <div className="stats-grid">
            <div className="stat-card">
              <h3>0</h3>
              <p>Estudiantes</p>
            </div>
            <div className="stat-card">
              <h3>0</h3>
              <p>Cursos</p>
            </div>
            <div className="stat-card">
              <h3>0%</h3>
              <p>Promedio</p>
            </div>
          </div>
        </div>

        <div className="card">
          <h2>💬 Comentarios y Sugerencias</h2>
          <p>Envía tus ideas o mejoras para la plataforma.</p>
          <form onSubmit={handleSubmitFeedback} className="form">
            <textarea
              rows="4"
              placeholder="Escribe tu comentario o sugerencia aquí..."
              value={comment}
              onChange={(e) => setComment(e.target.value)}
            />
            <button type="submit" className="btn-primary" disabled={sending}>
              {sending ? 'Enviando...' : 'Enviar comentario'}
            </button>
          </form>
        </div>

        <div className="card">
          <h2>✏️ Crear Contenido</h2>
          <button className="btn-primary" disabled>
            Crear Lección (Próximamente)
          </button>
        </div>
      </main>
    </div>
  );
}
