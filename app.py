import flask
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    con = sqlite3.connect('sigma.db', check_same_thread=False)
    cur = con.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            text TEXT NOT NULL
    );''')
    con.commit()
    con.close()

# Инициализация базы данных при старте приложения
init_db()

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/post')
def post():
    con = sqlite3.connect('sigma.db')
    cur = con.cursor()
    cur.execute("SELECT * FROM users")
    posts = cur.fetchall()  # Получаем все записи как список
    con.close()  # Закрываем соединение
    return render_template('post.html', posts=posts)  # Передаем список записей

@app.route('/create', methods=['GET', 'POST'])
def create():
    try:
        if request.method == 'POST':
           title = request.form['title']
           text = request.form['text']

           con = sqlite3.connect('sigma.db')
           cur = con.cursor()
           cur.execute('''INSERT INTO users (title, text) VALUES (?, ?)''', (title, text))
           con.commit()  # Сохраняем изменения
           con.close()  # Закрываем соединение

           return redirect(url_for('index'))  # Перенаправляем обратно на главную страницу
        else:
           return render_template('create.html')
    except:
        print('error')
        return render_template('create.html')
if __name__ == '__main__':
    app.run(debug=True)