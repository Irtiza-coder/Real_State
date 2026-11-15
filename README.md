# Real State Django Project

A Django real-estate website with public property search, agency and agent pages,
account flows, and responsive dashboards.

## Local setup (Windows PowerShell)

Python 3.13 is recommended because the pinned Pillow release provides a Windows
wheel for that version.

```powershell
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

## Quality checks

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
python manage.py collectstatic --noinput
```

## Configuration

Development defaults work locally. Configure these environment variables for a
deployment:

- `DJANGO_SECRET_KEY`: a long, random production secret.
- `DJANGO_DEBUG`: set to `False` in production.
- `DJANGO_ALLOWED_HOSTS`: comma-separated hostnames.
- `EMAIL_HOST_PASSWORD`: mail provider app password if email is enabled.

When `DJANGO_DEBUG=False`, HTTPS redirect, secure cookies, and HSTS are enabled.

## Responsive design

The public pages and dashboards use Bootstrap breakpoints with additional rules
in `real_state/static/css/responsive.css`. The main stylesheets use a versioned
URL in the shared templates so browsers do not mix CSS cached from another local
checkout.
