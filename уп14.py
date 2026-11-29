import tkinter as tk
from tkinter import messagebox
import psycopg

DB_CONFIG = {
    "dbname": "postgres",
    "user": "postgres",
    "password": "123",
    "host": "localhost",
    "port": "5432"
}


def check_login():
    login = login_entry.get().strip()
    password = password_entry.get()

    if not login or not password:
        messagebox.showwarning("Ошибка", "Заполните логин и пароль")
        return

    try:
        with psycopg.connect(**DB_CONFIG) as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT login, client_password, role FROM clients WHERE login = %s",
                    (login,)
                )
                user = cursor.fetchone()
    except psycopg.Error as error:
        messagebox.showerror("Ошибка базы данных", str(error))
        return

    if user is None:
        messagebox.showerror("Ошибка входа", "Пользователь не найден")
        return

    db_login, db_password, db_role = user

    if password != db_password:
        messagebox.showerror("Ошибка входа", "Неверный пароль")
        return

    if db_role != "operator":
        messagebox.showerror("Доступ запрещён", "Войти могут только операторы")
        return

    messagebox.showinfo("Успешный вход", f"САЛАМ, {db_login}!")
    root.destroy()
    open_operator_window(db_login)


def open_operator_window(login):
    window = tk.Tk()
    window.title("Прокат костюмов — оператор")
    window.geometry("400x250")

    tk.Label(window, text=f"САЛАМ, {login}!", font=("Arial", 16)).pack(pady=30)
    tk.Label(window, text="Вы вошли в систему с ролью оператора", font=("Arial", 11)).pack(pady=10)
    tk.Button(window, text="Закрыть", command=window.destroy).pack(pady=20)

    window.mainloop()


root = tk.Tk()
root.title("Прокат костюмов — авторизация")
root.geometry("400x300")
root.resizable(False, False)

tk.Label(root, text="Вход в систему", font=("Arial", 20, "bold")).pack(pady=20)

tk.Label(root, text="Логин").pack()
login_entry = tk.Entry(root, width=30)
login_entry.pack(pady=5)

tk.Label(root, text="Пароль").pack()
password_entry = tk.Entry(root, width=30, show="*")
password_entry.pack(pady=5)

tk.Button(root, text="Войти", width=20, command=check_login).pack(pady=25)

root.mainloop()