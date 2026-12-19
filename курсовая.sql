CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    login TEXT NOT NULL UNIQUE,
    user_password INT NOT NULL,
    full_name TEXT NOT NULL,
    group_name TEXT
);

CREATE TABLE events (
    event_id SERIAL PRIMARY KEY,
    event_title TEXT NOT NULL UNIQUE,
    event_date TEXT NOT NULL
);

CREATE TABLE formats (
    format_id SERIAL PRIMARY KEY,
    format_name TEXT NOT NULL UNIQUE
);

CREATE TABLE events_formats (
    events_format_id SERIAL PRIMARY KEY,
    event_id INT REFERENCES events(event_id),
    format_id INT REFERENCES formats(format_id)
);

CREATE TABLE registrations (
    registration_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    events_format_id INT REFERENCES events_formats(events_format_id),
    status TEXT NOT NULL DEFAULT 'записан'
);

INSERT INTO users (login, user_password, full_name, group_name) VALUES
('ivan_99', 1111, 'Иванов Иван Иванович', '4ИП-3-23'),
('anna_s', 2222, 'Смирнова Анна Сергеевна', '4ИП-3-23'),
('sergey_pro', 3333, 'Соколов Сергей Павлович', '4ИП-3-23'),
('elena_kn', 4444, 'Кузнецова Елена Андреевна', '3ИП-2-24'),
('dmitry_v', 5555, 'Волков Дмитрий Олегович', '3ИП-2-24');

INSERT INTO events (event_title, event_date) VALUES
('Хакатон по разработке', '2026-12-10 10:00'),
('Мастер-класс по Git и SQL', '2026-12-15 14:30'),
('День открытых дверей', '2026-12-20 11:00'),
('Турнир по киберспорту', '2026-12-22 16:00'),
('Студенческая конференция', '2026-12-25 12:00');

INSERT INTO formats (format_name) VALUES
('Актовый зал'),
('Компьютерный класс'),
('Аудитория 305'),
('Онлайн-трансляция'),
('Спортивный зал');

INSERT INTO events_formats (event_id, format_id) VALUES
(1, 2),
(2, 3),
(3, 1),
(4, 2),
(5, 1);

INSERT INTO registrations (user_id, events_format_id, status) VALUES
(1, 1, 'записан'),
(2, 1, 'посетил'),
(3, 2, 'записан');
