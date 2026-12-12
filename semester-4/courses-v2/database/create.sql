--- export $(grep -v '^#' .env | xargs)
--- fish: set -x DATABASE_URL "postgresql://username:password@hostname:5432/dbname?sslmode=require"

-- To działa pojedynczo:
-- psql "$DATABASE_URL" -f create.sql

CREATE TYPE role_enum AS ENUM ('USER', 'EDITOR', 'ADMIN');
CREATE TYPE difficulty_enum AS ENUM ('EASY', 'MEDIUM', 'HARD');
 -- CREATE TYPE subject_enum AS ENUM ('MATH', 'PHYSICS', 'ENGLISH');
CREATE TYPE quiz_enum AS ENUM ('SINGLE', 'MULTY', 'TEXT');
CreATE TYPE type_enum AS ENUM ('IMAGE', 'TEXT', 'QUIZ');
CREATE TYPE application_status_enum AS ENUM ('PENDING', 'ACCEPTED', 'REJECTED');
CREATE TYPE achievement_status_enum AS ENUM ('LOCKED', 'IN_PROGRESS', 'UNLOCKED');

-- ===================
-- ACCOUNT
-- ===================
CREATE TABLE account (
    id BIGSERIAL PRIMARY KEY,
    data TIMESTAMP,
    email VARCHAR(255),
    exp INTEGER,
    lvl INTEGER,
    password VARCHAR(255),
    role role_enum,
    username VARCHAR(255),
    imageurl VARCHAR(255)
);

-- ===================
-- COURSES
-- ===================
CREATE TABLE courses (
    id BIGSERIAL PRIMARY KEY,
    description VARCHAR(255),
    difficulty difficulty_enum,
    name VARCHAR(255),
    editor_id BIGINT REFERENCES account(id)
);

-- ===================
-- SUBJECT
-- ===================
create TABLE subjects (
    id BIGSERIAL PRIMARY KEY,
    subject VARCHAR(255) UNIQUE
);

-- ===================
-- SUBJECT_COURSES
-- ===================

CREATE TABLE subject_courses (
    id BIGSERIAL PRIMARY KEY,
    subject_id BIGINT REFERENCES subjects(id) ON DELETE CASCADE,
    course_id BIGINT REFERENCES courses(id) ON DELETE CASCADE
);

-- ===================
-- APPLICATIONS
-- ===================
CREATE TABLE applications (
    id BIGSERIAL PRIMARY KEY,
    send_date DATE NOT NULL,
    status application_status_enum NOT NULL,
    account_id BIGINT NOT NULL UNIQUE REFERENCES account(id) ON DELETE CASCADE,
    type VARCHAR(255) NOT NULL,
    decision_date DATE
);
ALTER TABLE applications DROP CONSTRAINT applications_account_id_key;

-- ===================
-- LESSON
-- ===================
CREATE TABLE lessons (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(255),
    course_id BIGINT REFERENCES courses(id) ON DELETE CASCADE,
    order_number INTEGER
);
-- ===================
-- QUIZ
-- ===================
CREATE TABLE quiz (
    id BIGSERIAL PRIMARY KEY,
    title VARCHAR(255),
    description VARCHAR(255),
    exp INTEGER
);

-- ===================
-- COMPONENTS
-- ===================
CREATE TABLE components (
    id BIGSERIAL PRIMARY KEY,
    image_url VARCHAR(255),
    text_content TEXT,
    order_number INTEGER,
    type type_enum,
    lesson_id BIGINT REFERENCES lessons(id) ON DELETE CASCADE,
    quiz_id BIGINT REFERENCES quiz(id) ON DELETE CASCADE
);


-- ===================
-- QUIZ_QUESTION
-- ===================
CREATE TABLE quiz_question (
    id BIGSERIAL PRIMARY KEY,
    type quiz_enum,
    question VARCHAR(2000) NOT NULL,
    quiz_id BIGINT NOT NULL REFERENCES quiz(id) ON DELETE CASCADE
);

-- ===================
-- QUIZ_ANSWER
-- ===================
CREATE TABLE quiz_answer (
    id BIGSERIAL PRIMARY KEY,
    is_correct BOOLEAN,
    answer VARCHAR(2000) NOT NULL,
    question_id BIGINT NOT NULL REFERENCES quiz_question(id) ON DELETE CASCADE
);

-- ===================
-- STUDENT_COURSES
-- ===================
CREATE TABLE student_courses (
    id BIGSERIAL PRIMARY KEY,
    course_id BIGINT REFERENCES courses(id) ON DELETE CASCADE,
    student_id BIGINT REFERENCES account(id) ON DELETE CASCADE,
    rating INTEGER,
    is_active BOOLEAN DEFAULT TRUE
);
ALTER TABLE student_courses ADD CONSTRAINT unique_student_course UNIQUE (student_id, course_id);


-- ===================
-- STUDENT_LESSON
-- ===================
CREATE TABLE student_lesson (
    id BIGSERIAL PRIMARY KEY,
    is_done BOOLEAN NOT NULL,
    student_courses_id BIGINT NOT NULL REFERENCES student_courses(id) ON DELETE CASCADE,
    lesson_id BIGINT NOT NULL REFERENCES lessons(id) ON DELETE CASCADE,
    UNIQUE (student_courses_id, lesson_id)
);

-- ===================
-- STUDENT_QUIZ
-- ===================
CREATE TABLE student_quiz (
    id BIGSERIAL PRIMARY KEY,
    answers_correct INTEGER NOT NULL,
    answers_incorrect INTEGER NOT NULL,
    student_lesson_id BIGINT NOT NULL REFERENCES student_lesson(id) ON DELETE CASCADE,
    quiz_id BIGINT NOT NULL REFERENCES quiz(id) ON DELETE CASCADE,
    UNIQUE (student_lesson_id, quiz_id)
);

-- ===================
-- FORUM_MESSAGES
-- ===================

CREATE TABLE forum_messages (
    id BIGSERIAL PRIMARY KEY,
    sender_id BIGINT NOT NULL REFERENCES account(id) ON DELETE CASCADE,
    parent_id BIGINT NULL REFERENCES forum_messages(id) ON DELETE CASCADE,
    message VARCHAR(1000) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ===================
-- COMMENT
-- ===================
CREATE TABLE comment (
    id BIGSERIAL PRIMARY KEY,
    text VARCHAR(2000) NOT NULL,
    account_id BIGINT NOT NULL REFERENCES account(id) ON DELETE CASCADE,
    course_id BIGINT REFERENCES courses(id) ON DELETE CASCADE,
    lesson_id BIGINT REFERENCES lessons(id) ON DELETE CASCADE,
    date TIMESTAMP NOT NULL
);

------- PARTYCJONOWANIE


CREATE TABLE comment (
    id BIGSERIAL,
    text VARCHAR(2000) NOT NULL,
    account_id BIGINT NOT NULL REFERENCES account(id) ON DELETE CASCADE,
    course_id BIGINT REFERENCES courses(id) ON DELETE CASCADE,
    lesson_id BIGINT REFERENCES lessons(id) ON DELETE CASCADE,
    date TIMESTAMP NOT NULL,
    PRIMARY KEY (id, date)
) PARTITION BY RANGE (date);

CREATE TABLE comment_2026_06 PARTITION OF comment
    FOR VALUES FROM ('2026-06-01') TO ('2026-07-01');

CREATE TABLE comment_2026_07 PARTITION OF comment
    FOR VALUES FROM ('2026-07-01') TO ('2026-08-01');

CREATE TABLE comment_default PARTITION OF comment DEFAULT;





------------

CREATE TABLE achievement (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT NOT NULL,
    required_val INTEGER NOT NULL
);

-- =========================
-- USER ACHIEVEMENT STATE
-- =========================
CREATE TABLE account_achievement (
    account_id BIGINT NOT NULL,
    achievement_id BIGINT NOT NULL,

    metric_val INT NOT NULL DEFAULT 0,
    status achievement_status_enum NOT NULL DEFAULT 'LOCKED',
    unlocked_at TIMESTAMP,

    PRIMARY KEY (account_id, achievement_id),

    FOREIGN KEY (account_id) REFERENCES account(id) ON DELETE CASCADE,
    FOREIGN KEY (achievement_id) REFERENCES achievement(id) ON DELETE CASCADE,

    CHECK (metric_val >= 0)
);

-- =========================
-- chat_messages
-- =========================

CREATE TABLE direct_messages (
    id SERIAL PRIMARY KEY,
    sender_id INT REFERENCES account(id) ON DELETE CASCADE,
    receiver_id INT REFERENCES account(id) ON DELETE CASCADE,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

--- PARTYCJONOWANIE

CREATE TABLE direct_messages (
    id SERIAL,
    sender_id INT REFERENCES account(id) ON DELETE CASCADE,
    receiver_id INT REFERENCES account(id) ON DELETE CASCADE,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id, created_at)
) PARTITION BY RANGE (created_at);

CREATE TABLE direct_messages_2026_06 PARTITION OF direct_messages
    FOR VALUES FROM ('2026-06-01') TO ('2026-07-01');

CREATE TABLE direct_messages_2026_07 PARTITION OF direct_messages
    FOR VALUES FROM ('2026-07-01') TO ('2026-08-01');

CREATE TABLE direct_messages_default PARTITION OF direct_messages DEFAULT;



-- =========================
-- INDEKSY
-- =========================
CREATE UNIQUE INDEX idx_account_email ON account(email);
CREATE UNIQUE INDEX idx_account_username ON account(username);
CREATE INDEX idx_courses_editor_id ON courses(editor_id);
CREATE INDEX idx_lessons_course_id ON lessons(course_id);
CREATE INDEX idx_subject_courses_subject_id ON subject_courses(subject_id);
CREATE INDEX idx_subject_courses_course_id ON subject_courses(course_id);
CREATE INDEX idx_student_courses_course_id ON student_courses(course_id);
CREATE INDEX idx_components_lesson_id ON components(lesson_id);
CREATE INDEX idx_components_quiz_id ON components(quiz_id);
CREATE INDEX idx_quiz_question_quiz_id ON quiz_question(quiz_id);
CREATE INDEX idx_quiz_answer_question_id ON quiz_answer(question_id);
CREATE INDEX idx_forum_messages_sender_id ON forum_messages(sender_id);
CREATE INDEX idx_forum_messages_parent_id ON forum_messages(parent_id);
CREATE INDEX idx_direct_messages_chat_flow ON direct_messages(sender_id, receiver_id, created_at);
CREATE INDEX idx_comment_course_date ON comment(course_id, date);
CREATE INDEX idx_comment_lesson_date ON comment(lesson_id, date);