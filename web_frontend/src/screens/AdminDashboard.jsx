import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { authService } from '../services/authService';
import '../styles/Dashboard.css';

export function AdminDashboard() {
  const navigate = useNavigate();
  const { user, token, logout } = useAuth();
  const [teachers, setTeachers] = useState([]);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState(null);
  const [newTeacher, setNewTeacher] = useState({
    email: '',
    full_name: '',
    institution: '',
  });
  const [newUser, setNewUser] = useState({
    full_name: '',
    username: '',
    email: '',
    password: '',
    role: 'estudiante',
    documento_tipo: 'CC',
    documento_numero: '',
  });
  const [showForm, setShowForm] = useState(false);
  const [dbSummary, setDbSummary] = useState(null);
  const [grades, setGrades] = useState([]);
  const [feedbackItems, setFeedbackItems] = useState([]);

  useEffect(() => {
    if (!token) return;
    loadTeachers();
    loadDbSummary();
    loadGrades();
    loadFeedback();
  }, [token]);

  const loadTeachers = async () => {
    setLoading(true);
    try {
      const data = await authService.getAuthorizedTeachers(token);
      setTeachers(data.teachers || []);
    } catch (error) {
      setMessage({ text: 'Error al cargar profesores: ' + error.message, type: 'error' });
    } finally {
      setLoading(false);
    }
  };

  const loadDbSummary = async () => {
    try {
      const data = await authService.getAdminDbSummary(token);
      setDbSummary(data);
    } catch (error) {
      setMessage({ text: 'Error al cargar resumen de BD: ' + error.message, type: 'error' });
    }
  };

  const loadGrades = async () => {
    try {
      const data = await authService.getAdminGrades(token);
      setGrades(data.students || []);
    } catch (error) {
      setMessage({ text: 'Error al cargar calificaciones: ' + error.message, type: 'error' });
    }
  };

  const loadFeedback = async () => {
    try {
      const data = await authService.getAdminFeedback(token);
      setFeedbackItems(data.feedback || []);
    } catch (error) {
      setMessage({ text: 'Error al cargar comentarios: ' + error.message, type: 'error' });
    }
  };

  const handleCreateUser = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage(null);

    try {
      await authService.createUser(token, newUser);
      setMessage({ text: '✅ Usuario creado correctamente', type: 'success' });
      setNewUser({
        full_name: '',
        username: '',
        email: '',
        password: '',
        role: 'estudiante',
        documento_tipo: 'CC',
        documento_numero: '',
      });
      loadDbSummary();
    } catch (error) {
      setMessage({ text: '❌ Error: ' + error.message, type: 'error' });
    } finally {
      setLoading(false);
    }
  };

  const handleAuthorizeTeacher = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      await authService.authorizeTeacher(
        token,
        newTeacher.email,
        newTeacher.full_name,
        newTeacher.institution
      );
      setMessage({ text: '✅ Profesor autorizado correctamente', type: 'success' });
      setNewTeacher({ email: '', full_name: '', institution: '' });
      setShowForm(false);
      loadTeachers();
    } catch (error) {
      setMessage({ text: '❌ Error: ' + error.message, type: 'error' });
    } finally {
      setLoading(false);
    }
  };

  const handleRemoveTeacher = async (teacherId) => {
    if (!window.confirm('¿Eliminar esta autorización?')) return;

    setLoading(true);
    try {
      await authService.removeAuthorizedTeacher(token, teacherId);
      setMessage({ text: '✅ Profesor eliminado', type: 'success' });
      loadTeachers();
    } catch (error) {
      setMessage({ text: '❌ Error: ' + error.message, type: 'error' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <div className="header-left">
          <h1>🎯 Panel de Administrador</h1>
          <p>Hola, {user?.full_name}</p>
        </div>
        <div className="header-right">
          <span className="role-badge admin">Admin</span>
          <button onClick={() => {
            logout();
            navigate('/login');
          }} className="logout-btn">
            Cerrar Sesión
          </button>
        </div>
      </header>

      <main className="dashboard-content">
        {message && (
          <div className={`message ${message.type}`}>
            {message.text}
          </div>
        )}

        <div className="card">
          <h2>🗄️ Resumen de Base de Datos</h2>
          {dbSummary ? (
            <div className="stats-grid">
              <div className="stat-card">
                <h3>{dbSummary.total_users}</h3>
                <p>Usuarios totales</p>
              </div>
              <div className="stat-card">
                <h3>{dbSummary.total_students}</h3>
                <p>Estudiantes</p>
              </div>
              <div className="stat-card">
                <h3>{dbSummary.total_teachers}</h3>
                <p>Profesores</p>
              </div>
              <div className="stat-card">
                <h3>{dbSummary.total_quiz_attempts}</h3>
                <p>Intentos de quiz</p>
              </div>
              <div className="stat-card">
                <h3>{dbSummary.total_feedback}</h3>
                <p>Comentarios</p>
              </div>
              <div className="stat-card">
                <h3>{dbSummary.total_authorized_teachers}</h3>
                <p>Profesores autorizados</p>
              </div>
            </div>
          ) : (
            <p>Cargando resumen...</p>
          )}
        </div>

        <div className="card">
          <h2>🎓 Calificaciones de Estudiantes</h2>
          {grades.length === 0 ? (
            <p className="empty-message">No hay calificaciones disponibles</p>
          ) : (
            <table className="table">
              <thead>
                <tr>
                  <th>Estudiante</th>
                  <th>Email</th>
                  <th>Lecciones</th>
                  <th>Quizzes</th>
                  <th>Promedio</th>
                </tr>
              </thead>
              <tbody>
                {grades.map((student) => (
                  <tr key={student.id}>
                    <td>{student.full_name || student.username}</td>
                    <td>{student.email}</td>
                    <td>{student.completed_lessons}</td>
                    <td>{student.quiz_attempts}</td>
                    <td>{student.average_score}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>

        <div className="card">
          <h2>💬 Comentarios y Sugerencias</h2>
          {feedbackItems.length === 0 ? (
            <p className="empty-message">Aún no hay comentarios</p>
          ) : (
            <div className="feedback-list">
              {feedbackItems.map((item) => (
                <div key={item.id} className="feedback-item">
                  <div className="feedback-meta">
                    <strong>{item.role}</strong> • {new Date(item.created_at).toLocaleString('es-ES')}
                  </div>
                  <p>{item.comment}</p>
                </div>
              ))}
            </div>
          )}
        </div>

        <div className="card">
          <h2>� Crear Profesor o Estudiante</h2>
          <form onSubmit={handleCreateUser} className="form">
            <input
              type="text"
              placeholder="Nombre completo"
              value={newUser.full_name}
              onChange={(e) => setNewUser({ ...newUser, full_name: e.target.value })}
              required
            />
            <input
              type="text"
              placeholder="Usuario"
              value={newUser.username}
              onChange={(e) => setNewUser({ ...newUser, username: e.target.value })}
              required
            />
            <input
              type="email"
              placeholder="Email"
              value={newUser.email}
              onChange={(e) => setNewUser({ ...newUser, email: e.target.value })}
              required
            />
            <input
              type="password"
              placeholder="Contraseña"
              value={newUser.password}
              onChange={(e) => setNewUser({ ...newUser, password: e.target.value })}
              required
            />
            <div className="row-inputs">
              <select
                value={newUser.role}
                onChange={(e) => setNewUser({ ...newUser, role: e.target.value })}
              >
                <option value="estudiante">Estudiante</option>
                <option value="profesor">Profesor</option>
              </select>
              <select
                value={newUser.documento_tipo}
                onChange={(e) => setNewUser({ ...newUser, documento_tipo: e.target.value })}
              >
                <option value="CC">CC</option>
                <option value="TI">TI</option>
                <option value="CE">CE</option>
                <option value="PP">PP</option>
                <option value="NIT">NIT</option>
              </select>
            </div>
            <input
              type="text"
              placeholder="Número de documento"
              value={newUser.documento_numero}
              onChange={(e) => setNewUser({ ...newUser, documento_numero: e.target.value })}
              required
            />
            <div className="form-buttons">
              <button type="submit" disabled={loading} className="btn-primary">
                {loading ? 'Guardando...' : 'Crear Usuario'}
              </button>
            </div>
          </form>
        </div>

        <div className="card">
          <h2>📚 Gestionar Profesores Autorizados</h2>

          {!showForm ? (
            <button onClick={() => setShowForm(true)} className="btn-primary">
              ➕ Autorizar Nuevo Profesor
            </button>
          ) : (
            <form onSubmit={handleAuthorizeTeacher} className="form">
              <input
                type="email"
                placeholder="Email del profesor"
                value={newTeacher.email}
                onChange={(e) => setNewTeacher({ ...newTeacher, email: e.target.value })}
                required
              />
              <input
                type="text"
                placeholder="Nombre completo"
                value={newTeacher.full_name}
                onChange={(e) =>
                  setNewTeacher({ ...newTeacher, full_name: e.target.value })
                }
              />
              <input
                type="text"
                placeholder="Institución"
                value={newTeacher.institution}
                onChange={(e) =>
                  setNewTeacher({ ...newTeacher, institution: e.target.value })
                }
              />
              <div className="form-buttons">
                <button type="submit" disabled={loading} className="btn-primary">
                  {loading ? 'Guardando...' : 'Autorizar Profesor'}
                </button>
                <button
                  type="button"
                  onClick={() => setShowForm(false)}
                  className="btn-secondary"
                >
                  Cancelar
                </button>
              </div>
            </form>
          )}

          <div className="teachers-list">
            <h3>Profesores Autorizados ({teachers.length})</h3>
            {loading && !teachers.length ? (
              <p>Cargando...</p>
            ) : teachers.length === 0 ? (
              <p className="empty-message">No hay profesores autorizados</p>
            ) : (
              <table className="table">
                <thead>
                  <tr>
                    <th>Email</th>
                    <th>Nombre</th>
                    <th>Institución</th>
                    <th>Autorizado</th>
                    <th>Acción</th>
                  </tr>
                </thead>
                <tbody>
                  {teachers.map((teacher) => (
                    <tr key={teacher.id}>
                      <td>{teacher.email}</td>
                      <td>{teacher.full_name || '-'}</td>
                      <td>{teacher.institution || '-'}</td>
                      <td>
                        {new Date(teacher.authorized_at).toLocaleDateString('es-ES')}
                      </td>
                      <td>
                        <button
                          onClick={() => handleRemoveTeacher(teacher.id)}
                          className="btn-delete"
                          disabled={loading}
                        >
                          🗑️ Eliminar
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}
