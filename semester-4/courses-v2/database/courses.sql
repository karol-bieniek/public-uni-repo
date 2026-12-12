CREATE OR REPLACE FUNCTION add_course(
  p_name   VARCHAR,
  p_description VARCHAR,
  p_difficulty VARCHAR,
  p_editor_id BIGINT
)
RETURNS BIGINT AS
$$
DECLARE
  v_course_id BIGINT;
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM account WHERE id = p_editor_id AND role != 'USER'
  ) THEN
    RAISE EXCEPTION 'editor (account) id % does not exist or lacks permission', p_editor_id;
  END IF;

  INSERT INTO courses (name, description, difficulty, editor_id)
  VALUES (
    p_name,
    p_description,
    p_difficulty::difficulty_enum,
    p_editor_id
  )
  RETURNING id INTO v_course_id;

  RETURN v_course_id;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION add_subject(
  p_course_id BIGINT,
  p_subject VARCHAR
)
RETURNS VOID AS
$$
DECLARE
  v_subject_id BIGINT;
BEGIN
  INSERT INTO subjects (subject)
  VALUES (p_subject)
  ON CONFLICT (subject) DO NOTHING
  RETURNING id INTO v_subject_id;

  IF v_subject_id IS NULL THEN
    SELECT id INTO v_subject_id
    FROM subjects
    WHERE subject = p_subject;
  END IF;
  INSERT INTO subject_courses (subject_id, course_id)
  VALUES (v_subject_id, p_course_id);

END;
$$ LANGUAGE plpgsql;



CREATE OR REPLACE FUNCTION get_course_details(p_course_id BIGINT)
RETURNS JSONB AS $$
DECLARE
    v_course_rec RECORD;
    v_subjects JSONB;
    v_lessons JSONB := '[]'::jsonb;
    v_lesson_rec RECORD;
    v_components JSONB;
BEGIN
    -- 1. Fetch the basic course info
    SELECT * INTO v_course_rec FROM courses WHERE id = p_course_id;

    IF NOT FOUND THEN
        RETURN NULL;
    END IF;

    -- 2. Fetch Subjects
    SELECT COALESCE(jsonb_agg(s.subject), '[]'::jsonb) INTO v_subjects
    FROM subject_courses sc
    JOIN subjects s ON sc.subject_id = s.id
    WHERE sc.course_id = p_course_id;

    -- 3. Loop through lessons
    FOR v_lesson_rec IN
        SELECT id, name FROM lessons WHERE course_id = p_course_id ORDER BY order_number ASC
    LOOP

        -- 4. Fetch components and nested Quiz data
        SELECT COALESCE(jsonb_agg(comp_data), '[]'::jsonb) INTO v_components
        FROM (
            SELECT
                c.id,
                c.type,
                c.quiz_id,
                CASE
                    WHEN c.type = 'TEXT' THEN jsonb_build_object('text', c.text_content)
                    WHEN c.type = 'IMAGE' THEN jsonb_build_object('url', c.image_url)
                    WHEN c.type = 'QUIZ' THEN (
                        -- NESTED QUIZ FETCH
                        SELECT jsonb_build_object(
                            'id', q.id,
                            'title', q.title,
                            'description', q.description,
                            'exp', q.exp,
                            'questions', (
                                SELECT COALESCE(jsonb_agg(que_data), '[]'::jsonb)
                                FROM (
                                    SELECT
                                        qq.id,
                                        qq.type,
                                        qq.question,
                                        (
                                            SELECT COALESCE(jsonb_agg(ans_data), '[]'::jsonb)
                                            FROM (
                                                SELECT id, is_correct, answer
                                                FROM quiz_answer
                                                WHERE question_id = qq.id
                                            ) ans_data
                                        ) as answers
                                    FROM quiz_question qq
                                    WHERE qq.quiz_id = q.id
                                ) que_data
                            )
                        )
                        FROM quiz q WHERE q.id = c.quiz_id
                    )
                    ELSE jsonb_build_object('info', 'Empty content')
                END as content
            FROM components c
            WHERE c.lesson_id = v_lesson_rec.id
            ORDER BY c.order_number ASC
        ) comp_data;

        v_lessons := v_lessons || jsonb_build_object(
            'id', v_lesson_rec.id,
            'name', v_lesson_rec.name,
            'components', v_components
        );
    END LOOP;

    RETURN jsonb_build_object(
        'id', v_course_rec.id,
        'name', v_course_rec.name,
        'description', v_course_rec.description,
        'difficulty', v_course_rec.difficulty,
        'editor_id', v_course_rec.editor_id,
        'subjects', v_subjects,
        'lessons', v_lessons
    );
END;
$$ LANGUAGE plpgsql;



CREATE OR REPLACE PROCEDURE enroll_to_course(p_course_id BIGINT, p_student_id BIGINT)
LANGUAGE plpgsql
AS $$
DECLARE
  v_student_courses_id BIGINT;
  v_rows_inserted INT;
BEGIN
  INSERT INTO student_courses (course_id, student_id)
  VALUES (p_course_id, p_student_id)
  ON CONFLICT (student_id, course_id)
  DO NOTHING
  RETURNING id INTO v_student_courses_id;

  GET DIAGNOSTICS v_rows_inserted = ROW_COUNT;

  IF v_rows_inserted > 0 THEN -- jeśli NIE było konflitu to v_rows_inserted = 0
      -- był konfilt nie było konfliktu
    INSERT INTO student_lesson (student_courses_id, lesson_id, is_done)
      SELECT v_student_courses_id, l.id, FALSE
      FROM lessons l
      WHERE l.course_id = p_course_id;

  ELSE -- jeśli był konflit to v_rows_inserted = 0
      -- był konfilt
    UPDATE student_courses SET is_active = TRUE WHERE student_id = p_student_id AND course_id = p_course_id;
  END IF;

END;
$$;


CREATE OR REPLACE FUNCTION get_course_rating(p_course_id BIGINT)
RETURNS FLOAT AS
$$
DECLARE
  v_rating FLOAT;
BEGIN
  SELECT AVG(rating) INTO v_rating
  FROM student_courses
  WHERE course_id = p_course_id AND rating IS NOT NULL;
  RETURN v_rating;
END;
$$ LANGUAGE plpgsql;


CREATE OR REPLACE FUNCTION submit_course_rating(p_student_id BIGINT, p_course_id BIGINT, p_rating INT)
RETURNS VOID AS
$$
BEGIN
  UPDATE student_courses
  SET rating = p_rating
  WHERE student_id = p_student_id AND course_id = p_course_id;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION get_courses_by_editor(
  p_user_id BIGINT
)
RETURNS TABLE (
  id BIGINT,
  name VARCHAR,
  description VARCHAR,
  difficulty difficulty_enum,
  editor_id BIGINT,
  subjects VARCHAR[],
  avg_rating NUMERIC,
  popularity BIGINT
) AS
$$
DECLARE
  v_user_role role_enum; 
BEGIN

  SELECT role INTO v_user_role
  FROM account
  WHERE account.id = p_user_id;

  IF v_user_role IS NULL THEN
    RAISE EXCEPTION 'Account with ID % does not exist', p_user_id;
  END IF;

  RETURN QUERY
  SELECT
      c.id,
      c.name,
      c.description,
      c.difficulty,
      c.editor_id,
      COALESCE(ARRAY_AGG(DISTINCT s.subject) FILTER (WHERE s.subject IS NOT NULL), '{}') AS subjects,
      COALESCE(ROUND(AVG(sc.rating) FILTER (WHERE sc.rating IS NOT NULL), 1), 0.0) AS avg_rating,
      COUNT(sc.id) FILTER (WHERE sc.is_active = TRUE) AS popularity
  FROM courses c
  LEFT JOIN subject_courses sc_join ON c.id = sc_join.course_id
  LEFT JOIN subjects s ON sc_join.subject_id = s.id
  LEFT JOIN student_courses sc ON c.id = sc.course_id
  WHERE 
      (v_user_role = 'ADMIN') 
      OR 
      (v_user_role = 'EDITOR' AND c.editor_id = p_user_id)
  GROUP BY c.id
  ORDER BY c.id DESC;
END;
$$ LANGUAGE plpgsql;