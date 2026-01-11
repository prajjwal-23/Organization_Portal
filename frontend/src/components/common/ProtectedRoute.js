import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

const ProtectedRoute = ({ children, requireOrganization, requireMember }) => {
    const { user, loading } = useAuth();

    if (loading) {
        return <div className="loading">Loading...</div>;
    }

    if (!user) {
        return <Navigate to="/" replace />;
    }

    if (requireOrganization && user.user_type !== 'organization') {
        return <Navigate to="/member/dashboard" replace />;
    }

    if (requireMember && user.user_type !== 'member') {
        return <Navigate to="/organization/dashboard" replace />;
    }

    return children;
};

export default ProtectedRoute;
