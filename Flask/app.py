from flask import Flask, render_template, request, redirect, url_for, abort
import sqlite3

app = Flask(__name__) 

def connect_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

# перейдем к твоей ошибке
@app.route('/')
def index():
    conn = connect_db()
    # cars это прееменная = conn.execute - это у нас команда которая заставляет sqlite3  делать запрос к файлу
    # Запросы у нас делаються в формате SQL обязательно должны быть ''. Команда select - выбирает название столбцов или все при момощи * from - из какой таблицы
    cars = conn.execute('SELECT * FROM Orders').fetchall() # вот запрос к БД.. как он работает ?
    conn.close()
    return render_template('index.html', cars=cars)

@app.route('/catalog')
def catalog():
    brand = request.args.get('brand', '').lower()
    model = request.args.get('model', '').lower()  
    price = request.args.get('price', '')

    conn = connect_db()
    query = "SELECT * FROM Auto WHERE 1=1"
    params = []

    if brand:
        query += " AND LOWER(name) Like?"
        params.append(f"%{brand}%")

    if model:
        query += " AND LOWER(name) Like?"
        params.append(f"%{model}%")

    if price:
        if price == "2350":
            query += " AND price <= ?"
            params.append(3700000)
        elif price == "3700000-5400000":
            query += " AND price  ? AND ?"
            params.extend([3700000,5400000])
        elif price == "5400000":
            query += " AND price >= ?"
            params.append(5400000)

    cars = conn.execute(query, params).fetchall()
    conn.close()
    return render_template("catalog.html", cars=cars)

@app.route('/car/<int:car_id>')
def car_detail(car_id):
    conn = connect_db()
    car = conn.execute('SELECT * FROM Auto id = ?', (car_id,)).fetchone()
    conn.close()
    if car is None:
        abort( 404 )
    return render_template('car_detail.html', car=car)

@app.route('/order', methods=['POST'])
def order():
    car_id = request.form.get('auto_id')
    name = request.form.get('name')
    surname = request.form.get('surname')
    email = request.form.get('email')

    if not all([car_id, name, surname, email]):
        return "Ошибка: все поля обязательны!"

    conn = connect_db()
    conn.execute("""
        INSERT INTO Orders (car_id, name, surname, email, phone)
        VALUES (?, ?, ?, ?, ?)
    """, (car_id, name, surname, email))
    conn.commit()
    conn.close()

    return redirect(url_for('thank_you'))

@app.route('/Спасибо')
def thank_you():
    return render_template('st.html')

@app.route('/orders')
def orders():
    conn = connect_db()
    orders = conn.execute('SELECT * ').fetchall()
    conn.close()
    return render_template('orders.html', orders=orders)

if __name__ == '__main__':
    app.run (debug=True)