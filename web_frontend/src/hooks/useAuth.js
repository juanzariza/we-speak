import { useEffect, useState } from 'react';

export function useAuth() {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const storedToken = localStorage.getItem('token');
    const storedUser = localStorage.getItem('user');
    
    if (storedToken && storedUser) {
      try {
        setToken(storedToken);
        setUser(JSON.parse(storedUser));
      } catch (error) {
        console.error('Error parsing stored user:', error);
        localStorage.removeItem('token');
        localStorage.removeItem('user');
      }
    }
    
    setLoading(false);
  }, []);

  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setToken(null);
    setUser(null);
  };

  const role = user?.role?.toLowerCase?.() || '';
  const isAdmin = role === 'admin';
  const isTeacher = role === 'profesor';
  const isStudent = role === 'estudiante';

  return {
    user,
    token,
    loading,
    isAdmin,
    isTeacher,
    isStudent,
    logout,
    isAuthenticated: !!token,
    setUser,
    setToken,
  };
}
