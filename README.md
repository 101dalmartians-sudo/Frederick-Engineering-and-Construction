# Frederick Engineering and Construction Corporate Website

Modern, responsive corporate website built with Django, Bootstrap 5, HTML5, CSS3, JavaScript, and PostgreSQL-compatible configuration.

## Features

- Multi-page corporate website (Home, About, Services, Safety, Projects, Careers, Contact, Get A Quote)
- Industrial red/black/white brand styling
- SEO-ready metadata, Open Graph, sitemap.xml, robots.txt
- PostgreSQL-ready settings via environment variables
- Media uploads for project images, team photos, logos, documents
- Dynamic admin-managed content for:
  - Projects
  - Services
  - Career Opportunities
  - Applications
  - Quote Requests
  - Testimonials
  - Client Logos
  - Website Content Blocks
- Custom admin dashboard cards and recent application panel
- Pagination and search/filtering
- CSRF protection and server-side form validation
- Responsive design and lazy-loaded images

## Apps

- core
- services
- projects
- careers
- quotes
- contact
- testimonials

## Quick Start

1. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Copy environment file:

```bash
copy .env.example .env
```

3. Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create admin user:

```bash
python manage.py createsuperuser
```

5. Run development server:

```bash
python manage.py runserver
```

## PostgreSQL Setup

Set the following variable in `.env`:

- DATABASE_URL

Example:

```bash
DATABASE_URL=postgres://USER:PASSWORD@HOST:PORT/DBNAME
```

If `DATABASE_URL` is not set, SQLite is used by default for local development.

## Admin Dashboard

Open `/admin/` and manage all content modules. The dashboard includes counters for:

- Total Projects
- Active Vacancies
- Pending Quotes
- Contact Requests
- Recent Applications
