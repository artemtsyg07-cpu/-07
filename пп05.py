import psycopg


with psycopg.connect(
    dbname="postgres",
    user="postgres",
    password="123",
    host="localhost"
) as conn:

    cur = conn.cursor()

    while True:
        print("""
===== УЧЁТ МЕРОПРИЯТИЙ КОЛЛЕДЖА =====
1. Просмотреть мероприятия
2. Записать студента
3. Просмотреть участников
0. Выход
""")

        choice = input("Выберите действие: ")

        if choice == "1":
            cur.execute("SELECT * FROM events")
            for row in cur.fetchall():
                print(row)

        elif choice == "2":
            student = int(input("ID студента: "))
            event = int(input("ID мероприятия: "))

            cur.execute("""
                INSERT INTO registrations
                (student_id, event_id, registration_status)
                VALUES (%s, %s, 'Записан')
                ON CONFLICT (student_id, event_id) DO NOTHING
            """, (student, event))

            print("Студент записан!")

        elif choice == "3":
            event = int(input("ID мероприятия: "))

            cur.execute("""
                SELECT s.student_name, g.group_name,
                       r.registration_status
                FROM registrations r
                JOIN students s ON r.student_id = s.student_id
                JOIN groups g ON s.group_id = g.group_id
                WHERE r.event_id = %s
            """, (event,))

            for row in cur.fetchall():
                print(row)

        elif choice == "0":
            break
