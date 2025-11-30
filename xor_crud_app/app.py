from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from crypto import encrypt_text, decrypt_text

app = Flask(__name__)
app.secret_key = 'dev-xor-demo'  

DB_CONFIG = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': '',
    'database': 'crud_xor',
    'autocommit': True,
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def index():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT id, title, content, created_at FROM notes ORDER BY id DESC")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('index.html', notes=rows)

@app.route('/create', methods=['GET', 'POST'])
def create_note():
    if request.method == 'POST':
        title = request.form['title'] or ''
        content = request.form['content'] or ''
        password = request.form['password'] or ''
        if not password:
            flash('Encryption password required', 'danger')
            return redirect(url_for('create_note'))
        etitle = encrypt_text(title, password)
        econtent = encrypt_text(content, password)
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO notes (title, content) VALUES (%s, %s)", (etitle, econtent))
        cur.close()
        conn.close()
        flash('Note created (stored encrypted)', 'success')
        return redirect(url_for('index'))
    return render_template('create.html')

@app.route('/view/<int:note_id>', methods=['GET','POST'])
def view_note(note_id):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT id, title, content, created_at FROM notes WHERE id=%s", (note_id,))
    note = cur.fetchone()
    cur.close()
    conn.close()
    if not note:
        flash('Note not found', 'warning')
        return redirect(url_for('index'))
    decrypted = None
    if request.method == 'POST':
        password = request.form['password'] or ''
        if not password:
            flash('Password required to decrypt', 'danger')
            return redirect(url_for('view_note', note_id=note_id))
        dtitle = decrypt_text(note['title'], password)
        dcontent = decrypt_text(note['content'], password)
        decrypted = {'title': dtitle, 'content': dcontent}
    return render_template('view.html', note=note, decrypted=decrypted)

@app.route('/edit/<int:note_id>', methods=['GET','POST'])
def edit_note(note_id):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT id, title, content FROM notes WHERE id=%s", (note_id,))
    note = cur.fetchone()
    cur.close()
    conn.close()
    if not note:
        flash('Note not found', 'warning')
        return redirect(url_for('index'))
    if request.method == 'POST':
        password = request.form['password'] or ''
        if not password:
            flash('Password required to decrypt for editing', 'danger')
            return redirect(url_for('edit_note', note_id=note_id))
        dtitle = decrypt_text(note['title'], password)
        dcontent = decrypt_text(note['content'], password)
        if 'save' in request.form:
          
            new_title = request.form['title_plain'] or ''
            new_content = request.form['content_plain'] or ''
            etitle = encrypt_text(new_title, password)
            econtent = encrypt_text(new_content, password)
            conn = get_db()
            cur = conn.cursor()
            cur.execute("UPDATE notes SET title=%s, content=%s WHERE id=%s", (etitle, econtent, note_id))
            cur.close()
            conn.close()
            flash('Note updated', 'success')
            return redirect(url_for('view_note', note_id=note_id))
        return render_template('edit.html', note=note, decrypted={'title': dtitle, 'content': dcontent}, password=password)
    return render_template('edit.html', note=note, decrypted=None)

@app.route('/delete/<int:note_id>', methods=['POST'])
def delete_note(note_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM notes WHERE id=%s", (note_id,))
    cur.close()
    conn.close()
    flash('Note deleted', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
