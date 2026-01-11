import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import api from '../../services/api';
import './../../style/OrganizationDashboard.css';

const OrganizationDashboard = () => {
    const [members, setMembers] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');
    const { user, logout } = useAuth();
    const navigate = useNavigate();

    // Helper function to get full URL for media files
    const getMediaUrl = (path) => {
        if (!path) return '';
        // Check if path already contains full URL
        if (path.startsWith('http://') || path.startsWith('https://')) {
            return path;
        }
        // Otherwise prepend base URL
        return `http://localhost:8000${path}`;
    };

    useEffect(() => {
        fetchMembers();
    }, []);

    const fetchMembers = async () => {
        try {
            const response = await api.get('/organization/members/');
            setMembers(response.data);
            setError('');
        } catch (err) {
            setError('Failed to load members');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const handleLogout = async () => {
        await logout();
        navigate('/');
    };

    if (loading) {
        return <div className="loading">Loading...</div>;
    }

    return (
        <div className="dashboard-container">
            <header className="dashboard-header">
                <div>
                    <h1>Organization Dashboard</h1>
                    <p className="welcome-text">Welcome, {user?.profile?.organization_name || user?.username}</p>
                </div>
                <button onClick={handleLogout} className="btn-logout">Logout</button>
            </header>

            <div className="dashboard-content">
                <div className="section-header">
                    <h2>Members</h2>
                    <span className="member-count">{members.length} total members</span>
                </div>

                {error && <div className="error-message">{error}</div>}

                {members.length === 0 ? (
                    <div className="empty-state">
                        <p>No members found</p>
                    </div>
                ) : (
                    <div className="members-grid">
                        {members.map((member) => (
                            <div key={member.id} className="member-card">
                                <div className="member-avatar">
                                    {member.profile_picture ? (
                                        <img src={getMediaUrl(member.profile_picture)} alt={member.full_name} />
                                    ) : (
                                        <div className="avatar-placeholder">
                                            {member.full_name.charAt(0).toUpperCase()}
                                        </div>
                                    )}
                                </div>
                                <div className="member-info">
                                    <h3>{member.full_name}</h3>
                                    <p className="member-detail"><strong>Username:</strong> {member.username}</p>
                                    <p className="member-detail"><strong>Email:</strong> {member.email}</p>
                                    <p className="member-detail"><strong>Phone:</strong> {member.phone_number}</p>
                                    <p className="member-detail"><strong>Address:</strong> {member.address}</p>
                                    {member.document && (
                                        <a
                                            href={getMediaUrl(member.document)}
                                            target="_blank"
                                            rel="noopener noreferrer"
                                            className="document-link"
                                        >
                                            View Document
                                        </a>
                                    )}
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
};

export default OrganizationDashboard;
