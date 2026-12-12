CREATE OR REPLACE FUNCTION get_users_completed_lessons(
    user_id INT
) 
RETURNS INT AS
$$
DECLARE
    completed_lessons_count INT;
BEGIN
    SELECT COUNT(DISTINCT sl.lesson_id) INTO completed_lessons_count
    FROM student_lesson sl
    JOIN student_courses sc ON sl.student_courses_id = sc.id
    WHERE sl.is_done = TRUE
      AND sc.student_id = user_id;

    RETURN completed_lessons_count;
END;
$$ LANGUAGE plpgsql;


CREATE OR REPLACE FUNCTION get_quiz_completion_information(
    p_user_id INT,
    p_quiz_id INT
)
RETURNS JSONB AS
$$
DECLARE
    result JSONB;
BEGIN
    SELECT jsonb_build_object(
        'answers_correct', sq.answers_correct,
        'answers_incorrect', sq.answers_incorrect
    ) INTO result
    FROM student_quiz sq
    JOIN student_lesson sl ON sq.student_lesson_id = sl.id
    JOIN student_courses sc ON sl.student_courses_id = sc.id
    WHERE sq.quiz_id = p_quiz_id
      AND sc.student_id = p_user_id;

    RETURN result;
END;
$$ LANGUAGE plpgsql;


CREATE OR REPLACE FUNCTION get_course_completion_information(
    p_user_id INT,
    p_course_id INT
)
RETURNS JSONB AS
$$
DECLARE
    result JSONB;
BEGIN
    SELECT jsonb_build_object(
        'lessons_completed', COUNT(DISTINCT sl.lesson_id),
        'total_lessons', (SELECT COUNT(*) FROM lessons l WHERE l.course_id = p_course_id)
    ) INTO result
    FROM student_lesson sl
    JOIN student_courses sc ON sl.student_courses_id = sc.id
    WHERE sl.is_done = TRUE
        AND sc.student_id = p_user_id
        AND sc.course_id = p_course_id;
    
    RETURN result;
END;
$$ LANGUAGE plpgsql;
            