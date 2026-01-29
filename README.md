# Datenwertschöpfung - Django Website

Website für die Datenwertschöpfung GmbH mit Anonymisierungs-Demo, Team-Seite und Services.

## Voraussetzungen

- Python 3.10 oder höher
- pip

## Installation

### 1. Virtual Environment erstellen

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Abhängigkeiten installieren

```bash
pip install -r requirements.txt
```

### 3. Datenbank initialisieren

```bash
python manage.py migrate
```

### 4. Admin-User erstellen (optional)

```bash
python manage.py createsuperuser
```

### 5. Server starten

```bash
python manage.py runserver
```

Die Website ist dann erreichbar unter: http://127.0.0.1:8000/

Admin-Panel: http://127.0.0.1:8000/admin/

## Projektstruktur

```
DWS/
├── dws_site/           # Django Projekt-Einstellungen
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── main/               # Haupt-App
│   ├── models.py       # TeamMember, Service, FAQ
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── templates/          # HTML Templates
│   ├── base.html
│   └── main/
├── static/             # CSS, JS, Bilder
│   └── images/
├── manage.py
└── requirements.txt
```

## Features

- **Responsive Design** mit Tailwind CSS
- **Dark/Light Mode** Toggle
- **Anonymisierungs-Demo** mit Live-Preview
- **Team-Seite** mit Mitarbeiter-Profilen
- **FAQ-Seiten** mit Akkordeon
- **Kontakt & Impressum**

## Technologien

- Django 5.2
- Tailwind CSS (via CDN)
- Font Awesome Icons
- SQLite (Entwicklung)
- Pillow (für ImageField im TeamMember Model - ermöglicht Foto-Upload via Admin)

## Lizenz

Proprietär - Datenwertschöpfung GmbH
