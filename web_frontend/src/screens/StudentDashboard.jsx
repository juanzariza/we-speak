import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { authService } from '../services/authService';
import '../styles/Dashboard.css';

export function StudentDashboard() {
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
          <h1>📚 Mi Espacio de Aprendizaje</h1>
          <p>Hola, {user?.full_name}</p>
        </div>
        <div className="header-right">
          <span className="role-badge student">Estudiante</span>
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
          <h2>⭐ Tu Progreso</h2>
          <div className="progress-info">
            <div className="progress-item">
              <span>Nivel: {user?.level || 1}</span>
              <div className="level-bar">
                <div className="level-fill" style={{ width: `${((user?.xp || 0) % 100)}%` }}></div>
              </div>
              <small>{user?.xp || 0} XP</small>
            </div>
            <div className="progress-item">
              <span>Racha: {user?.streak_days || 0} días 🔥</span>
            </div>
          </div>
        </div>

        <div className="card">
          <h2>📖 Mis Lecciones</h2>
          <div className="feature-placeholder">
            <p>Próximamente: Tus lecciones personalizadas</p>
          </div>
        </div>

        <div className="card">
          <h2>💬 Comentarios y Sugerencias</h2>
          <p>Comparte tu opinión para mejorar la plataforma.</p>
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
          <h2>🎓 Certificados</h2>
          <div className="feature-placeholder">
            <p>Próximamente: Certificados de completación</p>
          </div>
        </div>
      </main>
    </div>
  );
}
