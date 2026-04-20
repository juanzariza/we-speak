import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { authService } from '../services/authService';
import '../styles/LoginScreen.css';

export function LoginScreen() {
  const navigate = useNavigate();
  const { setUser, setToken, isAuthenticated } = useAuth();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [showtraditional, setShowTraditional] = useState(false);
  const [showRegister, setShowRegister] = useState(false);
  const [formData, setFormData] = useState({
    identifier: '',
    password: '',
  });
  const [registerData, setRegisterData] = useState({
    username: '',
    email: '',
    full_name: '',
    password: '',
    documento_tipo: 'CC',
    documento_numero: '',
  });

  // Si ya está autenticado, redirigir
  useEffect(() => {
    if (isAuthenticated) {
      const user = JSON.parse(localStorage.getItem('user') || '{}');
      const role = user.role?.toLowerCase?.();
      if (role === 'admin') navigate('/admin');
      else if (role === 'profesor') navigate('/teacher');
      else navigate('/student');
    }
  }, [isAuthenticated, navigate]);

  // Manejo del callback de Google
  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    const token = params.get('token');
    const userJson = params.get('user');

    if (token && userJson) {
      try {
        const user = JSON.parse(decodeURIComponent(userJson));
        localStorage.setItem('token', token);
        localStorage.setItem('user', JSON.stringify(user));
        setToken(token);
        setUser(user);

        // Limpiar URL
        window.history.replaceState({}, document.title, '/login');

        // Redirigir según rol
        setTimeout(() => {
          if (user.role === 'admin') navigate('/admin');
          else if (user.role === 'profesor') navigate('/teacher');
          else navigate('/student');
        }, 500);
      } catch (err) {
        setError('Error al procesar login: ' + err.message);
      }
    }

    const errorParam = params.get('error');
    if (errorParam) {
      setError('Error de Google: ' + errorParam);
    }
  }, [navigate, setToken, setUser]);

  const handleGoogleLogin = async () => {
    setLoading(true);
    setError(null);

    try {
      const data = await authService.getGoogleLoginUrl();
      window.location.href = data.authorization_url;
    } catch (err) {
      setError('Error al iniciar login con Google: ' + err.message);
      setLoading(false);
    }
  };

  const handleTraditionalLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      const result = await authService.login(formData.identifier, formData.password);
      localStorage.setItem('token', result.access_token);
      localStorage.setItem('user', JSON.stringify(result.user));
      setToken(result.access_token);
      setUser(result.user);

      setTimeout(() => {
        const role = result.user.role?.toLowerCase?.();
        if (role === 'admin') navigate('/admin');
        else if (role === 'profesor') navigate('/teacher');
        else navigate('/student');
      }, 500);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleRegister = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      const result = await authService.register(registerData);
      localStorage.setItem('token', result.access_token);
      localStorage.setItem('user', JSON.stringify(result.user));
      setToken(result.access_token);
      setUser(result.user);
      setShowRegister(false);

      setTimeout(() => {
        navigate('/student');
      }, 500);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <h1>🌍 WE SPEAK</h1>
        <p className="subtitle">Plataforma de Aprendizaje de Idiomas</p>

        {error && <div className="error-message">{error}</div>}

        {!showRegister && (
          <button
            className="google-btn"
            onClick={handleGoogleLogin}
            disabled={loading}
          >
            {loading ? '⏳ Procesando...' : '🔐 Login con Google'}
          </button>
        )}

        <div className="divider">
          <span>O</span>
        </div>

        {showRegister ? (
          <form onSubmit={handleRegister} className="traditional-form">
            <input
              type="text"
              placeholder="Nombre completo"
              value={registerData.full_name}
              onChange={(e) =>
                setRegisterData({ ...registerData, full_name: e.target.value })
              }
              required
            />
            <input
              type="text"
              placeholder="Usuario"
              value={registerData.username}
              onChange={(e) =>
                setRegisterData({ ...registerData, username: e.target.value })
              }
              required
            />
            <input
              type="email"
              placeholder="Email"
              value={registerData.email}
              onChange={(e) =>
                setRegisterData({ ...registerData, email: e.target.value })
              }
              required
            />
            <div className="row-inputs">
              <select
                value={registerData.documento_tipo}
                onChange={(e) =>
                  setRegisterData({ ...registerData, documento_tipo: e.target.value })
                }
              >
                <option value="CC">CC</option>
                <option value="TI">TI</option>
                <option value="CE">CE</option>
                <option value="PP">PP</option>
                <option value="NIT">NIT</option>
              </select>
              <input
                type="text"
                placeholder="Número de documento"
                value={registerData.documento_numero}
                onChange={(e) =>
                  setRegisterData({ ...registerData, documento_numero: e.target.value })
                }
                required
              />
            </div>
            <input
              type="password"
              placeholder="Contraseña"
              value={registerData.password}
              onChange={(e) =>
                setRegisterData({ ...registerData, password: e.target.value })
              }
              required
            />
            <button type="submit" disabled={loading} className="submit-btn">
              {loading ? 'Registrando...' : 'Crear cuenta'}
            </button>
            <button
              type="button"
              className="back-btn"
              onClick={() => {
                setShowRegister(false);
                setShowTraditional(false);
              }}
            >
              Volver al login
            </button>
          </form>
        ) : !showtraditional ? (
          <>
            <button
              className="traditional-toggle"
              onClick={() => setShowTraditional(true)}
              type="button"
            >
              ¿Usar usuario y contraseña?
            </button>
            <button
              className="traditional-toggle"
              onClick={() => {
                setShowRegister(true);
                setShowTraditional(false);
              }}
              type="button"
            >
              Registrarse como nuevo usuario
            </button>
          </>
        ) : (
          <form onSubmit={handleTraditionalLogin} className="traditional-form">
            <input
              type="text"
              placeholder="Usuario o email"
              value={formData.identifier}
              onChange={(e) =>
                setFormData({ ...formData, identifier: e.target.value })
              }
              required
            />
            <input
              type="password"
              placeholder="Contraseña"
              value={formData.password}
              onChange={(e) =>
                setFormData({ ...formData, password: e.target.value })
              }
              required
            />
            <button type="submit" disabled={loading} className="submit-btn">
              {loading ? 'Iniciando sesión...' : 'Iniciar Sesión'}
            </button>
            <button
              type="button"
              className="back-btn"
              onClick={() => setShowTraditional(false)}
            >
              Volver
            </button>
          </form>
        )}

        <div className="footer">
          <small>WE SPEAK © 2024 - Todos los derechos reservados</small>
        </div>
      </div>
    </div>
  );
}
