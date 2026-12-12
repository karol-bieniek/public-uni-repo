CREATE OR REPLACE FUNCTION add_comment(
  p_text VARCHAR,
  p_account_id BIGINT,
  p_lesson_or_course_id BIGINT,
  p_is_lesson BOOLEAN
)
RETURNS BIGINT AS
$$
DECLARE
  v_comment_id BIGINT;
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM account WHERE id = p_account_id
  ) THEN
    RAISE EXCEPTION 'account id % does not exist', p_account_id;
  END IF;
  IF p_is_lesson THEN
    IF NOT EXISTS (
      SELECT 1 FROM lessons WHERE id = p_lesson_or_course_id
    ) THEN
      RAISE EXCEPTION 'lesson id % does not exist', p_lesson_or_course_id;
    END IF;
    INSERT INTO comment (text, account_id, lesson_id, date)
    VALUES (p_text, p_account_id, p_lesson_or_course_id, CURRENT_TIMESTAMP)
    RETURNING id INTO v_comment_id;
  ELSE
    IF NOT EXISTS (
      SELECT 1 FROM courses WHERE id = p_lesson_or_course_id
    ) THEN
      RAISE EXCEPTION 'course id % does not exist', p_lesson_or_course_id;
    END IF;
    INSERT INTO comment (text, account_id, course_id, date)
    VALUES (p_text, p_account_id, p_lesson_or_course_id, CURRENT_TIMESTAMP)
    RETURNING id INTO v_comment_id;
  END IF;

  RETURN v_comment_id;
END;
$$ LANGUAGE plpgsql;


CREATE OR REPLACE FUNCTION show_comments(p_lesson_or_course_id BIGINT, p_is_lesson BOOLEAN)
RETURNS JSONB AS
$$
DECLARE
  v_comments JSONB;
BEGIN
  IF p_is_lesson THEN
    IF NOT EXISTS (
      SELECT 1 FROM lessons WHERE id = p_lesson_or_course_id
    ) THEN
      RAISE EXCEPTION 'lesson id % does not exist', p_lesson_or_course_id;
    END IF;
    SELECT jsonb_agg(jsonb_build_object(
      'comment_id', c.id,
      'text', c.text,
      'account_id', c.account_id,
      'date', to_char(date_trunc('second', c.date), 'YYYY-MM-DD HH24:MI:SS')
    ) ORDER BY c.date DESC) INTO v_comments
    FROM comment c
    WHERE c.lesson_id = p_lesson_or_course_id;
  ELSE
    IF NOT EXISTS (
      SELECT 1 FROM courses WHERE id = p_lesson_or_course_id
    ) THEN
      RAISE EXCEPTION 'course id % does not exist', p_lesson_or_course_id;
    END IF;
    SELECT jsonb_agg(jsonb_build_object(
      'comment_id', c.id,
      'text', c.text,
      'account_id', c.account_id,
      'date', to_char(date_trunc('second', c.date), 'YYYY-MM-DD HH24:MI:SS')
    ) ORDER BY c.date DESC) INTO v_comments
    FROM comment c
    WHERE c.course_id = p_lesson_or_course_id;
  END IF;
  RETURN COALESCE(v_comments, '[]'::jsonb);
END;
$$ LANGUAGE plpgsql;
