import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import api from '../../services/api';
import './../../style/MemberDashboard.css';

const MemberDashboard = () => {
    const [profile, setProfile] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');
    const [editing, setEditing] = useState(false);
    const [formData, setFormData] = useState({});
    const [uploading, setUploading] = useState(false);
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
        fetchProfile();
    }, []);

    const fetchProfile = async () => {
        try {
            const response = await api.get('/member/profile/');
            setProfile(response.data);
            setFormData({
                full_name: response.data.full_name,
                phone_number: response.data.phone_number,
                address: response.data.address,
            });
            setError('');
        } catch (err) {
            setError('Failed to load profile');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const handleInputChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value,
        });
    };

    const handleUpdateProfile = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');
        setSuccess('');

        try {
            const response = await api.put('/member/profile/', formData);
            setProfile(response.data);
            setEditing(false);
            setSuccess('Profile updated successfully!');
        } catch (err) {
            setError('Failed to update profile');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const handleFileUpload = async (e, fileType) => {
        const file = e.target.files[0];
        if (!file) return;

        setUploading(true);
        setError('');
        setSuccess('');

        const formData = new FormData();
        formData.append(fileType, file);

        try {
            const response = await api.post('/member/upload/', formData, {
                headers: {
                    'Content-Type': 'multipart/form-data',
                },
            });
            setProfile(response.data);
            setSuccess(`${fileType === 'profile_picture' ? 'Profile picture' : 'Document'} uploaded successfully!`);
        } catch (err) {
            setError('Failed to upload file');
            console.error(err);
        } finally {
            setUploading(false);
        }
    };

    const handleLogout = async () => {
        await logout();
        navigate('/');
    };

    if (loading && !profile) {
        return <div className="loading">Loading...</div>;
    }

    return (
        <div className="dashboard-container">
            <header className="dashboard-header">
                <div>
                    <h1>Member Dashboard</h1>
                    <p className="welcome-text">Welcome, {profile?.full_name || user?.username}</p>
                </div>
                <button onClick={handleLogout} className="btn-logout">Logout</button>
            </header>

            <div className="dashboard-content">
                {error && <div className="error-message">{error}</div>}
                {success && <div className="success-message">{success}</div>}

                <div className="profile-section">
                    <div className="profile-header">
                        <div className="profile-avatar">
                            {profile?.profile_picture ? (
                                <img src={getMediaUrl(profile.profile_picture)} alt={profile.full_name} />
                            ) : (
                                <div className="avatar-placeholder">
                                    {profile?.full_name?.charAt(0).toUpperCase() || 'M'}
                                </div>
                            )}
                            <label className="upload-btn">
                                <input
                                    type="file"
                                    accept="image/*"
                                    onChange={(e) => handleFileUpload(e, 'profile_picture')}
                                    disabled={uploading}
                                    style={{ display: 'none' }}
                                />
                                {uploading ? 'Uploading...' : 'Change Photo'}
                            </label>
                        </div>

                        <div className="profile-info">
                            <h2>{profile?.full_name}</h2>
                            <p><strong>Organization:</strong> {profile?.organization_name}</p>
                            <p><strong>Username:</strong> {profile?.username}</p>
                            <p><strong>Email:</strong> {profile?.email}</p>
                        </div>
                    </div>

                    <div className="profile-details">
                        <div className="section-header">
                            <h3>Profile Details</h3>
                            {!editing && (
                                <button onClick={() => setEditing(true)} className="btn-edit">Edit Profile</button>
                            )}
                        </div>

                        {editing ? (
                            <form onSubmit={handleUpdateProfile} className="edit-form">
                                <div className="form-group">
                                    <label>Full Name</label>
                                    <input
                                        type="text"
                                        name="full_name"
                                        value={formData.full_name}
                                        onChange={handleInputChange}
                                        required
                                    />
                                </div>

                                <div className="form-group">
                                    <label>Phone Number</label>
                                    <input
                                        type="text"
                                        name="phone_number"
                                        value={formData.phone_number}
                                        onChange={handleInputChange}
                                        required
                                    />
                                </div>

                                <div className="form-group">
                                    <label>Address</label>
                                    <textarea
                                        name="address"
                                        value={formData.address}
                                        onChange={handleInputChange}
                                        required
                                        rows="3"
                                    />
                                </div>

                                <div className="form-actions">
                                    <button type="submit" className="btn-primary" disabled={loading}>
                                        {loading ? 'Saving...' : 'Save Changes'}
                                    </button>
                                    <button
                                        type="button"
                                        onClick={() => setEditing(false)}
                                        className="btn-secondary"
                                        disabled={loading}
                                    >
                                        Cancel
                                    </button>
                                </div>
                            </form>
                        ) : (
                            <div className="detail-view">
                                <p><strong>Phone:</strong> {profile?.phone_number}</p>
                                <p><strong>Address:</strong> {profile?.address}</p>
                            </div>
                        )}
                    </div>

                    <div className="document-section">
                        <h3>Documents</h3>
                        {profile?.document ? (
                            <div className="document-item">
                                <a
                                    href={getMediaUrl(profile.document)}
                                    target="_blank"
                                    rel="noopener noreferrer"
                                    className="document-link"
                                >
                                    View Uploaded Document
                                </a>
                            </div>
                        ) : (
                            <p className="no-document">No document uploaded</p>
                        )}

                        <label className="upload-btn">
                            <input
                                type="file"
                                onChange={(e) => handleFileUpload(e, 'document')}
                                disabled={uploading}
                                style={{ display: 'none' }}
                            />
                            {uploading ? 'Uploading...' : profile?.document ? 'Replace Document' : 'Upload Document'}
                        </label>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default MemberDashboard;
