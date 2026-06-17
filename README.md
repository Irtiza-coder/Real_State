# Real Estate Platform (Django)

A full-featured real estate web application built with Django. The platform supports three types of users — normal users, agents, and agencies — each with their own dashboard and permissions for listing, browsing, and managing properties.

## Features

- **User roles**: Sign up and log in as a Normal User, Agent, or Agency, with role-based redirects and dashboards.
- **Property listings**: Create, edit, and delete property listings with title, location, price, bedrooms, bathrooms, area size/unit, description, and contact details.
- **Multiple images per property**: Upload several images per listing, with the ability to delete individual images later.
- **YouTube video embeds**: Attach a YouTube link to a property listing; the app automatically converts standard, shortened, and Shorts URLs into an embeddable player.
- **Agencies and agents**: Agencies can manage a roster of agents under them; agents have their own profile, profile picture, and assigned properties.
- **Search and filtering**: Browse properties filtered by purpose (sale/rent) or by agency.
- **Property and agency detail pages**: Dedicated detail views for individual properties and agencies.
- **Admin-style dashboards**: Separate dashboard views for managing properties depending on whether the logged-in user is a normal user, agent, or agency.

## Tech Stack

- **Backend**: Django 5.2
- **Database**: SQLite (development)
- **Image handling**: Pillow
- **Frontend**: Django templates, HTML/CSS

## Project Structure

```
REAL STATE PROJECT DJANGO/
├── project/            # Django project settings, URLs, WSGI/ASGI config
├── real_state/         # Main app: models, views, forms, templates, static files
│   ├── migrations/
│   ├── management/commands/   # Custom data import commands
│   ├── static/
│   └── templates/
├── logos/              # Sample agency logo assets
├── Project PICS/        # App screenshots (see below)
├── manage.py
└── requirements.txt
```

## Getting Started

### Prerequisites
- Python 3.10+
- pip

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/Irtiza-coder/Real_State.git
   cd Real_State
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser (optional, for Django admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Visit `http://127.0.0.1:8000/` in your browser.

> **Note:** This repository does not include the SQLite database file or uploaded media files. After setup, the database will start empty — sign up through the app to create users, agencies, agents, and property listings.


## Roadmap / Known Limitations

- Passwords are currently stored and compared in plain text and should be migrated to Django's built-in password hashing before any production or public-facing use.
- Email-based confirmation (signup/notifications) is scaffolded but not yet enabled.

## License

No license has been specified for this project yet.
