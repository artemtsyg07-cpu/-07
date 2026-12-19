import psycopg

conn = psycopg.connect(
    host="localhost",
    port="5432",
    dbname="postgres",
    user="postgres",
    password="123"
)

cur = conn.cursor()

def show(sql, params=()):
    cur.execute(sql, params)
    for row in cur.fetchall():
        print(*row, sep=" | ")

login = input("Логин: ")
password = int(input("Пароль: "))

cur.execute("""
    SELECT full_name FROM users
    WHERE login = %s AND user_password = %s
""", (login, password))

user = cur.fetchone()

if user:
    print("\nДобро пожаловать,", user[0])

    while True:
        print("""
  Учёт посещаемости студентов 

1. Мероприятия
2. Список студентов
3. Посещаемость
4. Записать студента
5. Изменить статус
0. Выход
""")

        choice = input("Выберите действие: ")

        if choice == "1":
            show("""
                SELECT e.event_title, e.event_date, f.format_name
                FROM events e
                LEFT JOIN events_formats ef ON e.event_id = ef.event_id
                LEFT JOIN formats f ON ef.format_id = f.format_id
            """)

        elif choice == "2":
            show("""
                SELECT user_id, full_name, group_name
                FROM users
            """)

        elif choice == "3":
            show("""
                SELECT u.full_name, u.group_name,
                       e.event_title, r.status
                FROM registrations r
                JOIN users u ON r.user_id = u.user_id
                JOIN events_formats ef
                    ON r.events_format_id = ef.events_format_id
                JOIN events e ON ef.event_id = e.event_id
            """)

        elif choice == "4":
            show("SELECT user_id, full_name FROM users")
            student = int(input("ID студента: "))

            show("""
                SELECT ef.events_format_id, e.event_title, f.format_name
                FROM events_formats ef
                JOIN events e ON ef.event_id = e.event_id
                JOIN formats f ON ef.format_id = f.format_id
            """)

            event = int(input("ID формата мероприятия: "))

            cur.execute("""
                INSERT INTO registrations
                (user_id, events_format_id, status)
                VALUES (%s, %s, 'записан')
            """, (student, event))

            conn.commit()
            print("Студент записан!")

        elif choice == "5":
            show("""
                SELECT r.registration_id, u.full_name,
                       e.event_title, r.status
                FROM registrations r
                JOIN users u ON r.user_id = u.user_id
                JOIN events_formats ef
                    ON r.events_format_id = ef.events_format_id
                JOIN events e ON ef.event_id = e.event_id
            """)

            registration = int(input("ID записи: "))
            status = input("Новый статус: ")

            cur.execute("""
                UPDATE registrations
                SET status = %s
                WHERE registration_id = %s
            """, (status, registration))

            conn.commit()
            print("Статус изменён!")

        elif choice == "0":
            break

        else:
            print("Неверный выбор!")

else:
    print("Неверный логин или пароль!")

cur.close()
conn.close()