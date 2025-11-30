# XOR Stream CRUD Demo (Flask + MySQL)

A simple demo application that implements CRUD (Create, Read, Update, Delete)
on a MySQL database and uses a symmetric **Stream XOR** encryption for the
stored fields.

This package includes:
- `app.py` - Flask web application (routes for listing, creating, editing, deleting notes)
- `crypto.py` - XOR stream encrypt/decrypt utilities
- `requirements.txt` - Python dependencies
- `db_dump.sql` - MySQL dump to create database & table
- `templates/` - HTML templates (Flask)
- `static/` - optional CSS
- `.gitignore`

## Quick overview
- Data fields `title` and `content` are encrypted using a password (symmetric key).
- The encrypted bytes are stored base64-encoded in the database.
- Use the same password to view / edit decrypted data.

## Prerequisites
- Python 3.10+ (should work with 3.8+)
- pip
- XAMPP (or any MySQL server). Default XAMPP MySQL settings (user `root`, no password) are used by default.

## Setup (step-by-step)

1. Start XAMPP and ensure MySQL is running.
2. Open phpMyAdmin (http://localhost/phpmyadmin) and import the SQL file `db_dump.sql`.
   - Or run: `mysql -u root < db_dump.sql` if you have mysql client.
3. Create a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Edit database connection in `app.py` if needed (host, user, password).
   Default uses: host=localhost, user=root, password='', database=xor_crud
5. Run the Flask app:
   ```bash
   export FLASK_APP=app.py
   flask run
   ```
   or: `python app.py`
6. Open your browser at http://127.0.0.1:5000
7. When creating or editing notes you will be asked for an **encryption password**.
   Use the same password to read or edit the note.

## How it works (short)
- `crypto.py` implements a stream XOR: it generates a repeating keystream
  from a passphrase (simple approach: derive bytes from repeated passphrase + counter).
- Encryption and decryption use the same function (XOR).
- Stored values are base64-encoded ciphertexts.

## Security notice
This is an educational demo. The XOR stream implemented here is intentionally simple.
Do NOT use it for real production secrets. Use a standard authenticated encryption
scheme (e.g. AES-GCM, libsodium) for real applications.

## Git / GitHub
To publish to GitHub:
```bash
git init
git add .
git commit -m "Initial XOR CRUD demo"
# create repo on GitHub and then:
git remote add origin https://github.com/USERNAME/REPO.git
git push -u origin main
```

Have fun! If you want, I can push this to a GitHub repo for you (I can't push directly from here).
