import json
import os
import unittest
import uuid

import psycopg2

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - optional convenience for local runs
    load_dotenv = None


REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _load_database_url():
    if load_dotenv is not None:
        load_dotenv(os.path.join(REPO_ROOT, ".env"))

    database_url = os.environ.get("DATABASE_URL")
    if not database_url:
        raise unittest.SkipTest("DATABASE_URL is not set")

    return database_url


def _normalize_json(value):
    if value is None:
        return None
    if isinstance(value, (dict, list)):
        return value
    return json.loads(value)


class DatabaseIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.connection = psycopg2.connect(_load_database_url())
        cls.connection.autocommit = False

    @classmethod
    def tearDownClass(cls):
        cls.connection.close()

    def setUp(self):
        self.cursor = self.connection.cursor()

    def tearDown(self):
        self.connection.rollback()
        self.cursor.close()

    def _unique_suffix(self):
        return uuid.uuid4().hex[:8]

    def _create_account(self, role, username_prefix="user"):
        suffix = self._unique_suffix()
        username = f"{username_prefix}_{suffix}"
        email = f"{username}@example.com"

        self.cursor.execute(
            """
            INSERT INTO account (username, password, email, exp, lvl, role, data)
            VALUES (%s, %s, %s, 0, 1, %s, NOW())
            RETURNING id
            """,
            (username, "secret", email, role),
        )

        return self.cursor.fetchone()[0]

    def _create_course(self, editor_id, name_prefix="course"):
        name = f"{name_prefix}_{self._unique_suffix()}"
        self.cursor.execute(
            "SELECT add_course(%s, %s, %s, %s)",
            (name, "Test description", "EASY", editor_id),
        )
        return self.cursor.fetchone()[0], name

    def _create_lesson(self, course_id, name_prefix="lesson"):
        name = f"{name_prefix}_{self._unique_suffix()}"
        self.cursor.execute(
            "SELECT add_lesson(%s, %s)",
            (name, course_id),
        )
        return self.cursor.fetchone()[0], name

    def test_core_database_objects_exist(self):
        expected_tables = [
            "account",
            "courses",
            "subjects",
            "subject_courses",
            "lessons",
            "components",
            "quiz",
            "quiz_question",
            "quiz_answer",
            "student_courses",
            "student_lesson",
            "student_quiz",
            "forum_messages",
            "comment",
            "achievement",
            "account_achievement",
            "applications",
        ]

        for table_name in expected_tables:
            self.cursor.execute("SELECT to_regclass(%s)", (table_name,))
            self.assertEqual(
                self.cursor.fetchone()[0],
                table_name,
                msg=f"Missing table: {table_name}",
            )

        expected_functions = [
            "add_course",
            "add_subject",
            "get_course_details",
            "enroll_to_course",
            "submit_course_rating",
            "add_lesson",
            "switch_lessons",
            "add_comment",
            "show_comments",
        ]

        for function_name in expected_functions:
            self.cursor.execute(
                """
                SELECT EXISTS (
                    SELECT 1
                    FROM pg_proc p
                    JOIN pg_namespace n ON n.oid = p.pronamespace
                    WHERE p.proname = %s
                )
                """,
                (function_name,),
            )
            self.assertTrue(
                self.cursor.fetchone()[0],
                msg=f"Missing function or procedure: {function_name}",
            )

    def test_course_creation_and_subject_assignment(self):
        editor_id = self._create_account("EDITOR", "editor")
        course_id, course_name = self._create_course(editor_id)

        for subject_name in ["Math", "Physics"]:
            self.cursor.execute("SELECT add_subject(%s, %s)", (course_id, subject_name))

        self.cursor.execute("SELECT get_course_details(%s)", (course_id,))
        course_details = _normalize_json(self.cursor.fetchone()[0])

        self.assertEqual(course_details["id"], course_id)
        self.assertEqual(course_details["name"], course_name)
        self.assertCountEqual(course_details["subjects"], ["Math", "Physics"])

        self.cursor.execute(
            "SELECT subject FROM subjects WHERE subject IN (%s, %s) ORDER BY subject",
            ("Math", "Physics"),
        )
        self.assertEqual([row[0] for row in self.cursor.fetchall()], ["Math", "Physics"])

    def test_enrollment_creates_student_course_and_lessons(self):
        editor_id = self._create_account("EDITOR", "editor")
        student_id = self._create_account("USER", "student")
        course_id, _ = self._create_course(editor_id)
        first_lesson_id, _ = self._create_lesson(course_id, "lesson_a")
        second_lesson_id, _ = self._create_lesson(course_id, "lesson_b")

        self.cursor.execute("CALL enroll_to_course(%s, %s)", (course_id, student_id))

        self.cursor.execute(
            "SELECT id, course_id, student_id, is_active FROM student_courses WHERE course_id = %s AND student_id = %s",
            (course_id, student_id),
        )
        student_course = self.cursor.fetchone()
        self.assertIsNotNone(student_course)
        self.assertEqual(student_course[1], course_id)
        self.assertEqual(student_course[2], student_id)
        self.assertTrue(student_course[3])

        self.cursor.execute(
            "SELECT lesson_id, is_done FROM student_lesson WHERE student_courses_id = %s ORDER BY lesson_id",
            (student_course[0],),
        )
        lesson_rows = self.cursor.fetchall()
        self.assertEqual(len(lesson_rows), 2)
        self.assertEqual([row[0] for row in lesson_rows], [first_lesson_id, second_lesson_id])
        self.assertEqual([row[1] for row in lesson_rows], [False, False])

        self.cursor.execute("SELECT get_course_rating(%s)", (course_id,))
        self.assertIsNone(self.cursor.fetchone()[0])

        self.cursor.execute(
            "SELECT submit_course_rating(%s, %s, %s)",
            (student_id, course_id, 5),
        )
        self.cursor.execute("SELECT get_course_rating(%s)", (course_id,))
        self.assertEqual(self.cursor.fetchone()[0], 5.0)

    def test_comments_are_stored_and_returned(self):
        author_id = self._create_account("USER", "author")
        editor_id = self._create_account("EDITOR", "editor")
        course_id, _ = self._create_course(editor_id)
        lesson_id, _ = self._create_lesson(course_id)

        course_comment_text = f"course comment {self._unique_suffix()}"
        lesson_comment_text = f"lesson comment {self._unique_suffix()}"

        self.cursor.execute(
            "SELECT add_comment(%s, %s, %s, %s)",
            (course_comment_text, author_id, course_id, False),
        )
        course_comment_id = self.cursor.fetchone()[0]

        self.cursor.execute(
            "SELECT add_comment(%s, %s, %s, %s)",
            (lesson_comment_text, author_id, lesson_id, True),
        )
        lesson_comment_id = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT show_comments(%s, %s)", (course_id, False))
        course_comments = _normalize_json(self.cursor.fetchone()[0])
        self.assertEqual(len(course_comments), 1)
        self.assertEqual(course_comments[0]["comment_id"], course_comment_id)
        self.assertEqual(course_comments[0]["text"], course_comment_text)

        self.cursor.execute("SELECT show_comments(%s, %s)", (lesson_id, True))
        lesson_comments = _normalize_json(self.cursor.fetchone()[0])
        self.assertEqual(len(lesson_comments), 1)
        self.assertEqual(lesson_comments[0]["comment_id"], lesson_comment_id)
        self.assertEqual(lesson_comments[0]["text"], lesson_comment_text)


if __name__ == "__main__":
    unittest.main(verbosity=2)