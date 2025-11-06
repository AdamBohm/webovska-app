# Webová Flask aplikace

Jednoduchá Flask aplikace s WTForms a SQLite databází. Aplikace je připravená pro spuštění lokálně i v Dockeru.

Lokální spuštění

1. Vytvořte virtuální prostředí (doporučeno):

```bash
python -m venv venv
source venv/bin/activate
```

2. Nainstalujte závislosti:

```bash
pip install -r requirements.txt
```

3. Spusťte aplikaci:

```bash
python app.py
```

Aplikace poběží na http://localhost:5000

Spuštění v Dockeru

1. Sestavte a spusťte pomocí docker-compose:

```bash
docker compose up --build
```

Poznámky

- Databáze je SQLite soubor `app.db` v kořeni projektu.
- Pro produkční nasazení doporučujeme nastavit silnější `SECRET_KEY` a použít robustnější DB server.

Migrace databáze (Flask-Migrate)

Po instalaci závislostí můžete spustit následující příkazy pro inicializaci migrací:

```bash
export FLASK_APP=app.py
flask db init
flask db migrate -m "Initial"
flask db upgrade
```

Tyto příkazy vytvoří adresář `migrations/` a použijí ho pro budoucí změny modelů.
