import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import '../styles/Dashboard.css';

export function UnauthorizedPage() {
  const navigate = useNavigate();
  const { logout } = useAuth();

  return (
    <div className="dashboard-container">
      <main className="dashboard-content">
        <div className="card" style={{ textAlign: 'center' }}>
          <h1>🚫 Acceso Denegado</h1>
          <p>No tienes permiso para acceder a esta página.</p>
          <div style={{ marginTop: '2rem' }}>
            <button
              onClick={() => navigate('/student')}
              className="btn-primary"
              style={{ marginRight: '1rem' }}
            >
              Ir al Dashboard
            </button>
            <button
              onClick={() => {
                logout();
                navigate('/login');
              }}
              className="btn-secondary"
            >
              Cerrar Sesión
            </button>
          </div>
        </div>
      </main>
    </div>
  );
}
