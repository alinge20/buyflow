import React, { createContext, useContext, useEffect, useMemo, useState } from 'react';
import { setAuthToken } from '@/services/api';

type AuthContextType = {
  token: string | null;
  login: (token: string) => void;
  logout: () => void;
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [token, setToken] = useState<string | null>(null);

  // Hydrate token from localStorage (web) on mount
  useEffect(() => {
    try {
      const stored = typeof window !== 'undefined' ? window.localStorage.getItem('auth_token') : null;
      if (stored) {
        setToken(stored);
        setAuthToken(stored);
      }
    } catch {
      // ignore
    }
  }, []);

  const login = (t: string) => {
    setToken(t);
    setAuthToken(t);
    try {
      if (typeof window !== 'undefined') window.localStorage.setItem('auth_token', t);
    } catch {
      // ignore
    }
  };

  const logout = () => {
    setToken(null);
    setAuthToken(null);
    try {
      if (typeof window !== 'undefined') window.localStorage.removeItem('auth_token');
    } catch {
      // ignore
    }
  };

  const value = useMemo(() => ({ token, login, logout }), [token]);
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = (): AuthContextType => {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used within AuthProvider');
  return ctx;
};
