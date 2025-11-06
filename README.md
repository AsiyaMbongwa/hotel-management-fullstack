# Hotel Management System

A full-stack web application for managing hotel operations, built with React frontend and Django REST API backend.

##  Features

- Room management with availability status
- Guest information management  
- RESTful API architecture
- Responsive React frontend
- Django admin panel for data management

##  Tech Stack

**Frontend:** React.js, Axios, CSS3
**Backend:** Django, Django REST Framework, SQLite
**Tools:** VS Code, Git, npm

##  Project Structure
├── backend/ # Django REST API
│ ├── hotel_app/ # Main application
│ ├── hotel_backend/ # Project settings
│ ├── manage.py
│ └── requirements.txt
├── frontend/ # React.js application
│ ├── src/
│ │ ├── components/ # React components
│ │ ├── services/ # API services
│ │ └── App.js
│ └── package.json
└── README.md


##  Quick Start

### Backend Setup:
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver

##Frontend Setup
cd frontend
npm install
npm start

API Endpoints
GET /api/rooms/ - List all rooms

GET /api/guests/ - List all guests

GET /api/bookings/ - List all bookings

👨‍💻 Author
Asiya Mbongwa 
