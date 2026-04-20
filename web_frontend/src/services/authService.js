const API_URL = 'http://localhost:8000';

export const authService = {
  // Obtener URL de login de Google
  async getGoogleLoginUrl() {
    const response = await fetch(`${API_URL}/auth/google/login`);
    if (!response.ok) throw new Error('Error al obtener URL de Google');
    return response.json();
  },

  // Obtener usuario actual
  async getCurrentUser(token) {
    if (!token) throw new Error('Token requerido');
    const response = await fetch(`${API_URL}/me?token=${token}`);
    if (!response.ok) throw new Error('Error al obtener usuario');
    return response.json();
  },

  // Login tradicional
  async login(username, password) {
    const response = await fetch(`${API_URL}/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        identifier: username,
        password: password,
      }),
    });
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Error en login');
    }
    return response.json();
  },

  // Registrar nuevo usuario
  async register(userData) {
    const response = await fetch(`${API_URL}/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(userData),
    });
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Error en registro');
    }
    return response.json();
  },

  async createUser(token, userData) {
    const response = await fetch(`${API_URL}/admin/create-user?token=${token}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(userData),
    });
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Error al crear usuario');
    }
    return response.json();
  },

  // Admin endpoints
  async authorizeTeacher(token, email, fullName, institution) {
    const response = await fetch(`${API_URL}/admin/authorize-teacher?token=${token}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: email,
        full_name: fullName,
        institution: institution,
      }),
    });
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Error al autorizar profesor');
    }
    return response.json();
  },

  async getAuthorizedTeachers(token) {
    const response = await fetch(`${API_URL}/admin/authorized-teachers?token=${token}`);
    if (!response.ok) throw new Error('Error al obtener profesores autorizados');
    return response.json();
  },

  async removeAuthorizedTeacher(token, teacherId) {
    const response = await fetch(`${API_URL}/admin/authorized-teachers/${teacherId}?token=${token}`, {
      method: 'DELETE',
    });
    if (!response.ok) throw new Error('Error al eliminar profesor');
    return response.json();
  },

  async changeUserRole(token, userId, newRole, reason = '') {
    const response = await fetch(`${API_URL}/admin/users/${userId}/role?token=${token}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        new_role: newRole,
        reason: reason,
      }),
    });
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Error al cambiar rol');
    }
    return response.json();
  },

  async submitFeedback(token, comment) {
    const response = await fetch(`${API_URL}/feedback?token=${token}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ comment }),
    });
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Error al enviar comentario');
    }
    return response.json();
  },

  async getAdminFeedback(token) {
    const response = await fetch(`${API_URL}/admin/feedback?token=${token}`);
    if (!response.ok) throw new Error('Error al obtener comentarios');
    return response.json();
  },

  async getAdminDbSummary(token) {
    const response = await fetch(`${API_URL}/admin/db-summary?token=${token}`);
    if (!response.ok) throw new Error('Error al obtener resumen de base de datos');
    return response.json();
  },

  async getAdminGrades(token) {
    const response = await fetch(`${API_URL}/admin/grades?token=${token}`);
    if (!response.ok) throw new Error('Error al obtener calificaciones');
    return response.json();
  },
};
