CREATE TABLE groups(
   group_id SERIAL PRIMARY KEY,
   group_name TEXT NOT NULL UNIQUE
);

CREATE TABLE students(
   student_id SERIAL PRIMARY KEY,
   student_name TEXT NOT NULL,
   group_id INT REFERENCES groups(group_id)
);

CREATE TABLE event_types(
   event_type_id SERIAL PRIMARY KEY,
   event_type_name TEXT NOT NULL UNIQUE
);

CREATE TABLE events(
   event_id SERIAL PRIMARY KEY,
   event_name TEXT NOT NULL,
   event_date DATE NOT NULL,
   event_location TEXT NOT NULL,
   event_type_id INT REFERENCES event_types(event_type_id)
);

CREATE TABLE registrations(
   registration_id SERIAL PRIMARY KEY,
   student_id INT REFERENCES students(student_id),
   event_id INT REFERENCES events(event_id),
   registration_status TEXT NOT NULL DEFAULT 'Записан'
);

SELECT
    r.registration_id,
    s.student_name,
    g.group_name,
    e.event_name,
    e.event_date,
    e.event_location,
    r.registration_status
FROM registrations r
JOIN students s ON r.student_id = s.student_id
JOIN groups g ON s.group_id = g.group_id
JOIN events e ON r.event_id = e.event_id;

SELECT
    e.event_name,
    COUNT(r.registration_id) AS total_participants
FROM events e
LEFT JOIN registrations r ON e.event_id = r.event_id
GROUP BY e.event_name
ORDER BY total_participants DESC;

UPDATE registrations
SET registration_status = 'Посетил'
WHERE registration_id = 3;

SELECT
    s.student_name,
    g.group_name
FROM students s
JOIN groups g ON s.group_id = g.group_id
WHERE g.group_name = 'ИС-21';

SELECT
    e.event_name,
    e.event_date,
    e.event_location,
    t.event_type_name
FROM events e
JOIN event_types t
ON e.event_type_id = t.event_type_id
WHERE t.event_type_name = 'Спортивное мероприятие';

SELECT
    rolname AS db_user,
    rolsuper AS is_admin,
    rolcreaterole AS can_create_roles,
    rolcreatedb AS can_create_db,
    rolcanlogin AS can_login
FROM pg_roles;

INSERT INTO event_types (event_type_name) VALUES
('Спортивное мероприятие'),
('Образовательное мероприятие'),
('Культурное мероприятие'),
('Научная конференция'),
('Творческий конкурс');

INSERT INTO events
(event_name, event_date, event_location, event_type_id) VALUES
('День знаний', '2027-09-01', 'Главный корпус', 3),
('Турнир по футболу', '2027-09-15', 'Спортивный зал', 1),
('Олимпиада по программированию', '2027-10-10', 'Аудитория 205', 2),
('Научная конференция', '2027-10-20', 'Актовый зал', 4),
('Конкурс талантов', '2027-11-05', 'Актовый зал', 5);

INSERT INTO students (student_name, group_id) VALUES
('Иван Иванов', 1),
('Анна Смирнова', 2),
('Сергей Петров', 3),
('Елена Кузнецова', 4),
('Дмитрий Волков', 5);

INSERT INTO groups (group_name) VALUES
('ИС-21'),
('ИС-22'),
('ПР-21'),
('ДИ-21'),
('ИС-23');

INSERT INTO registrations
(student_id, event_id, registration_status) VALUES
(6, 26, 'Посетил'),
(7, 26, 'Посетил'),
(8, 27, 'Записан'),
(9, 28, 'Посетил'),
(10, 29, 'Записан'),
(6, 30, 'Записан'),
(7, 28, 'Не посетил'),
(8, 29, 'Посетил');