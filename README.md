# WorldFest — Explore 50 Festivals Around the World 🌍

A Django-powered festival discovery website featuring **50 festivals from different countries and regions**. Explore cultural celebrations, religious observances, seasonal events, carnivals, music and arts festivals.

## Features

- Curated catalogue of 50 world festivals with country, region, typical month, category and emoji.
- Individual festival detail pages with background, traditions and useful external links.
- Search by festival name, country or description.
- Filter by region and category.
- Responsive design for desktop, tablet and mobile.
- Django ORM + SQLite database.
- Django Admin for managing festival records.



## Tech Stack

- Python 3
- Django
- SQLite
- HTML5, CSS3
- Google Fonts

## Project Structure

```text
puja_2026/
├── manage.py
├── requirements.txt
├── festival_explorer/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── festivals/
│   ├── management/commands/seed_festivals.py
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── templates/
│   ├── base.html
│   └── festivals/
│       ├── index.html
│       └── detail.html
└── static/css/style.css
```

## Run Locally (Ubuntu / Linux / macOS)

### 1. Clone the repository

```bash
git clone https://github.com/Arafat-shuvo/puja_2026.git
cd puja_2026
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create database tables

```bash
python manage.py makemigrations festivals
python manage.py migrate
```

### 5. Load the 50 festival records

```bash
python manage.py seed_festivals
``

Running the seed command again is safe: it updates existing festival records instead of creating duplicates.

### 6. Start the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## Admin Panel

Create an admin account:

```bash
python manage.py createsuperuser
``

Then visit **http://127.0.0.1:8000/admin/** to add, edit, search and manage festival entries.

## Notes About Festival Links and Dates

The catalogue links to official festival websites where available, or to relevant government tourism, cultural heritage or destination portals. A link is not necessarily the organiser's dedicated festival page. Festival dates can change every year; lunar-calendar and seasonal festivals are shown with approximate periods. Always check the linked source before planning a visit.

## Author

**Md. Arafat Hossain**  
GitHub: [@Arafat-shuvo](https://github.com/Arafat-shuvo)

---

Made for learning Django and exploring cultures around the world. ✨
