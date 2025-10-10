#  Файл init_db у тебя инцилизирует базу данных, то есть её создает. Понял ?
# база данных (бд) - это некий код + файл в которых мы можем хранить данные
# У тебя в жизни существуют 2 вида базы данных

#SQL - это язык запросов к БД.
import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# Это для сощздания таблицы EXISTS
cursor.execute("""
CREATE TABLE IF NOT EXISTS (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    year INTEGER NOT NULL,
    image_url TEXT
)
""")
# Это для сощздания таблицы Orders

cursor.execute("""
CREATE TABLE IF NOT EXISTS Orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    car_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    surname TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (car_id) REFERENCES Clothes(id)
)
""")

# заполнение таблицы данными и у тебя запрос не верный, где я выделил оно ломаеться 
cursor.execute("SELECT COUNT(*) FROM Auto")
if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO STOKMAN (name, price, year, mileage, image_url)
    VALUES (?, ?, ?, ?, ?)
    """, [
        ('Mercedes,https://i.pinimg.com/736x/13/96/c6/1396c65a97c2738c510664a64619682b.jpg'),
        ('Audi,https://static1.hotcarsimages.com/wordpress/wp-content/uploads/2022/05/2023-Audi-RS5-Coupe-Competition-Plus-Exterior.jpg'),
        ('BMW, https://avatars.mds.yandex.net/get-autoru-vos/5494481/7882f282e94059d6d3dc9ab500610e40/1200x900'),
        ('Hyundai, https://cdn.tts.ru/upload/mileage/1aa5f517bd412c6c01b0fc2a798577e6/11ce473ced42da632262cdd2c0ec9382.jpg'),
        ('Toyota, https://s16.stc.yc.kpcdn.net/share/i/12/10566084/wr-960.webp')
    ]) 

conn.commit() 

conn.close()
print("База данных и таблицы успешно созданы.")