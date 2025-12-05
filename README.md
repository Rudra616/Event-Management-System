🗂️ Event Management System API

A complete, production-ready Django REST Framework API for managing events, users, RSVPs, and reviews — built with secure authentication and role-based permissions.

✨ Features Overview
🔐 Authentication & User Management

🔑 JWT Authentication (Access + Refresh tokens)

📝 User Registration (auto-profile creation)

👤 Profile management (bio, location, avatar)

♻️ Token refresh endpoint

🎪 Event Management

➕ Create events (organizer auto-assigned)

🔓 Public & 🔒 Private event support

🔍 Event search + filtering

📄 Pagination (10 per page)

✏️ Update/Delete (Organizer only)

✋ RSVP System

Statuses:

✅ Going

🤔 Maybe

❌ Not Going

Rules:

1 RSVP per user/event

Update RSVP anytime

Required to access private events

⭐ Review System

🌟 Ratings (0–5 with validation)

💬 Comments

🛑 One review per user/event

🛠️ Full CRUD for own reviews

🔒 Security & Permissions

🛡️ IsOrganizerOrReadOnly

🔐 IsEventPublicOrInvited

🚫 Duplicate RSVP/Review prevention

🧹 SQL-injection safe (ORM)

✔️ Strong serializer validation

🛠️ Tech Stack
Backend

🐍 Django 6.0

⚙️ Django REST Framework

🔐 Simple JWT

🔍 Django Filter

🖼️ Pillow

Database

🗄️ SQLite (dev)

🐘 PostgreSQL-ready

📁 Project Structure
event_api/
├── event_api/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── events/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── permissions.py
│   ├── tests.py
│   └── templates/
│
├── manage.py
├── requirements.txt
├── .env.example
└── .gitignore

🚀 API Endpoints
🔐 Authentication
Method	Endpoint	Description
POST	/api/register/	Register
POST	/api/auth/login/	Login (JWT)
POST	/api/auth/refresh/	Refresh token
👤 User Profile
Method	Endpoint	Description
GET	/api/profile/	View profile
PATCH	/api/profile/	Update profile
🎪 Events
Method	Endpoint	Description
GET	/api/events/	List/search events
POST	/api/events/	Create event
GET	/api/events/{id}/	Event details
PUT/PATCH	/api/events/{id}/	Update (organizer only)
DELETE	/api/events/{id}/	Delete (organizer only)
✋ RSVP
Method	Endpoint	Description
POST	/api/events/{id}/rsvp/	Create RSVP
PATCH	/api/events/{id}/rsvp/update/	Update RSVP
⭐ Reviews
Method	Endpoint	Description
GET	/api/events/{id}/reviews/	List reviews
POST	/api/events/{id}/review/add/	Add review
PUT/PATCH	/api/events/{id}/reviews/{id}/	Update review
DELETE	/api/events/{id}/reviews/{id}/	Delete review
⚙️ Installation
1️⃣ Clone repo
git clone https://github.com/Rudra616/Event-Management-System.git
cd Event-Management-System

2️⃣ Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Configure environment
cp .env.example .env

5️⃣ Apply migrations
python manage.py migrate
python manage.py createsuperuser

6️⃣ Run server
python manage.py runserver


🌐 Visit: http://localhost:8000

🧪 API Testing Examples
Register
curl -X POST http://localhost:8000/api/register/ \
-H "Content-Type: application/json" \
-d '{"username":"testuser","email":"test@example.com","password":"password123"}'

Login
curl -X POST http://localhost:8000/api/auth/login/ \
-H "Content-Type: application/json" \
-d '{"username":"testuser","password":"password123"}'

Create Event
curl -X POST http://localhost:8000/api/events/ \
-H "Authorization: Bearer YOUR_TOKEN" \
-H "Content-Type: application/json" \
-d '{"title":"Python Meetup","description":"Monthly meetup","is_public":true}'

📊 Database Models
👤 UserProfile

Extends base User

Fields: full_name, bio, location, profile_picture

🎪 Event

Owned by user

Public or private

Auto-organizer assignment

✋ RSVP

One RSVP per user/event

Status choices: Going / Maybe / Not going

⭐ Review

One review per user/event

Rating (0–5)

🔐 Security Highlights

🔑 JWT with short-lived access tokens

🛡️ Permission checks for every action

🚫 Prevent duplicate RSVPs & reviews

🧩 Input validation everywhere

🧱 ORM avoids SQL injection

🎯 Use Cases
For Event Organizers:

📅 Create/manage events
👥 Track attendance
📊 View engagement

For Attendees:

📌 Browse events
✋ RSVP
⭐ Leave reviews

For Community Managers:

🔍 Filter/search events
📈 Analyze participation

⚠️ Error Handling

Example response:

{
  "error": "You have already RSVPed to this event."
}



🙏 Acknowledgments

Django / DRF

Simple JWT

Open-source community

🔗 GitHub Repository

👉 https://github.com/Rudra616/Event-Management-System
