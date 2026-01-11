import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import ProtectedRoute from './components/common/ProtectedRoute';
import Login from './components/auth/Login';
import OrganizationDashboard from './components/organization/OrganizationDashboard';
import MemberDashboard from './components/member/MemberDashboard';
import './style/App.css';

function AppRoutes() {
  const { user } = useAuth();

  return (
    <Routes>
      <Route
        path="/"
        element={
          user ? (
            user.user_type === 'organization' ? (
              <Navigate to="/organization/dashboard" replace />
            ) : (
              <Navigate to="/member/dashboard" replace />
            )
          ) : (
            <Login />
          )
        }
      />

      <Route
        path="/organization/dashboard"
        element={
          <ProtectedRoute requireOrganization>
            <OrganizationDashboard />
          </ProtectedRoute>
        }
      />

      <Route
        path="/member/dashboard"
        element={
          <ProtectedRoute requireMember>
            <MemberDashboard />
          </ProtectedRoute>
        }
      />

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

function App() {
  return (
    <Router>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </Router>
  );
}

export default App;
