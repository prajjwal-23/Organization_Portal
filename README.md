# Organization Portal

A full-stack web application for managing Organizations and their Members with role-based access control (RBAC) and strict data isolation.

## 🏗️ Architecture

- **Backend**: Django 6.0 + Django REST Framework 3.16
- **Frontend**: React 18 with React Router
- **Database**: SQLite (development) / PostgreSQL (production)
- **Authentication**: Token-based authentication
- **Security**: RBAC with data isolation

## ✨ Features

### For Organizations
- View all members belonging to the organization
- See member profiles, contact information, and uploaded documents
- Strict data isolation (can only see their own members)

### For Members
- View and edit personal profile
- Upload profile picture
- Upload documents
- View organization information

## 📋 Prerequisites

- Python 3.10+
- Node.js 18+
- pip (Python package manager)
- npm (Node package manager)

## 🚀 Quick Start

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django djangorestframework django-cors-headers psycopg2-binary Pillow
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Seed sample data**
   ```bash
   python manage.py seed_data
   ```

6. **Start backend server**
   ```bash
   python manage.py runserver
   ```

   Backend will be running at: `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory** (in a new terminal)
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start frontend development server**
   ```bash
   npm start
   ```

   Frontend will be running at: `http://localhost:3000`

## 🔑 Sample Credentials

### Organizations
| Username | Password | Organization Name |
|----------|----------|-------------------|
| org1 | org1pass123 | Tech Solutions Inc. |
| org2 | org2pass123 | Digital Innovations Ltd. |

### Members (Organization 1 - Tech Solutions Inc.)
| Username | Password | Full Name |
|----------|----------|-----------|
| member1 | member1pass123 | Alice Johnson |
| member2 | member2pass123 | Bob Williams |

### Members (Organization 2 - Digital Innovations Ltd.)
| Username | Password | Full Name |
|----------|----------|-----------|
| member3 | member3pass123 | Charlie Brown |
| member4 | member4pass123 | Diana Prince |

## 📁 Project Structure

```
TFE Assesment/
├── backend/
│   ├── core/                  # Django project settings
│   │   ├── settings.py        # Configuration
│   │   └── urls.py            # Main URL routing
│   ├── portal/                # Main application
│   │   ├── models.py          # User, Organization, Member models
│   │   ├── serializers.py     # DRF serializers
│   │   ├── views.py           # API views
│   │   ├── permissions.py     # Custom permission classes
│   │   ├── urls.py            # API URL routing
│   │   └── management/
│   │       └── commands/
│   │           └── seed_data.py  # Sample data seeding
│   ├── media/                 # Uploaded files
│   ├── manage.py
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── auth/
    │   │   │   └── Login.js           # Login page
    │   │   ├── organization/
    │   │   │   └── OrganizationDashboard.js  # Org dashboard
    │   │   ├── member/
    │   │   │   └── MemberDashboard.js        # Member dashboard
    │   │   └── common/
    │   │       └── ProtectedRoute.js         # Route protection
    │   ├── context/
    │   │   └── AuthContext.js         # Authentication state
    │   ├── services/
    │   │   └── api.js                 # Axios configuration
    │   ├── App.js                     # Main app component
    │   └── index.js
    ├── package.json
    └── README.md
```

## 🔐 Security Features

### Authentication
- Token-based authentication using Django REST Framework's TokenAuthentication
- Tokens stored securely in localStorage
- Automatic token validation on each API request

### Role-Based Access Control (RBAC)
- **IsOrganization**: Restricts access to Organization users only
- **IsMember**: Restricts access to Member users only
- **IsOwnerOrganization**: Ensures Organizations can only access their own Members
- **IsOwnerMember**: Ensures Members can only access their own profile

### Data Isolation
- Organizations can ONLY view Members that belong to them
- Members can ONLY view and edit their own profile
- Enforced at the database query level using Django ORM filtering

## 🌐 API Endpoints

### Authentication
- `POST /api/auth/login/` - Login (returns token and user info)
- `POST /api/auth/logout/` - Logout (invalidates token)

### Organization Endpoints
- `GET /api/organization/profile/` - Get organization profile
- `PUT /api/organization/profile/` - Update organization profile
- `GET /api/organization/members/` - List all members (filtered by organization)
- `GET /api/organization/members/{id}/` - Get specific member details
- `POST /api/organization/members/` - Create new member
- `PUT /api/organization/members/{id}/` - Update member
- `DELETE /api/organization/members/{id}/` - Delete member

### Member Endpoints
- `GET /api/member/profile/` - Get own profile
- `PUT /api/member/profile/` - Update own profile
- `POST /api/member/upload/` - Upload profile picture or document

## 🧪 Testing Data Isolation

1. **Login as Organization 1** (org1 / org1pass123)
   - You should see 2 members: Alice Johnson and Bob Williams

2. **Logout and login as Organization 2** (org2 / org2pass123)
   - You should see 2 different members: Charlie Brown and Diana Prince

3. **Login as Member** (member1 / member1pass123)
   - You can only view and edit your own profile
   - Cannot access other members' profiles

## 🗄️ Database Configuration

### Development (SQLite - Default)
The project is configured to use SQLite by default for easy setup.

### Production (PostgreSQL)
To use PostgreSQL, update `backend/core/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'organization_portal',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Then create the database:
```bash
createdb organization_portal
```

## 📝 Development Notes

### Backend
- Custom User model with `user_type` field (organization/member)
- One-to-One relationship between User and Organization/Member
- One-to-Many relationship between Organization and Members
- File uploads handled with Django's FileField and ImageField
- CORS enabled for frontend communication

### Frontend
- React Router for navigation
- Context API for authentication state management
- Axios for API communication with interceptors
- Protected routes based on user role
- Responsive design with modern CSS

## 🐛 Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Find and kill the process
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

**Migration errors:**
```bash
# Delete database and migrations
rm db.sqlite3
rm portal/migrations/0001_initial.py

# Recreate migrations
python manage.py makemigrations
python manage.py migrate
python manage.py seed_data
```

### Frontend Issues

**Port 3000 already in use:**
- The app will prompt to use a different port (usually 3001)
- Or manually specify: `PORT=3001 npm start`

**CORS errors:**
- Ensure backend is running on port 8000
- Check `CORS_ALLOWED_ORIGINS` in `backend/core/settings.py`

## 📦 Dependencies

### Backend
- django==6.0.1
- djangorestframework==3.16.1
- django-cors-headers==4.9.0
- psycopg2-binary==2.9.11
- Pillow==12.1.0

### Frontend
- react==18.3.1
- react-router-dom==7.1.3
- axios==1.7.9
