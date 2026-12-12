CREATE OR REPLACE FUNCTION add_lesson(
  p_name VARCHAR,
  p_course_id BIGINT
)
RETURNS BIGINT AS
$$
DECLARE
  v_lesson_id BIGINT;
  v_order_number INTEGER;
BEGIN
  SELECT COALESCE(MAX(order_number), -1) + 1
  INTO v_order_number
  FROM lessons
  WHERE course_id = p_course_id;

  INSERT INTO lessons (name, course_id, order_number)
  VALUES (p_name, p_course_id, v_order_number)
  RETURNING id INTO v_lesson_id;

  RETURN v_lesson_id;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION switch_lessons(
      p_lesson_id_1 BIGINT,
    p_lesson_id_2 BIGINT
)
RETURNS VOID AS
$$
DECLARE
    v_order_1 INTEGER;
    v_order_2 INTEGER;
BEGIN
    -- get first lesson order
    SELECT order_number
    INTO v_order_1
    FROM lessons
    WHERE id = p_lesson_id_1;

    -- get second lesson order
    SELECT order_number
    INTO v_order_2
    FROM lessons
    WHERE id = p_lesson_id_2;

    -- optional safety check
    IF v_order_1 IS NULL OR v_order_2 IS NULL THEN
        RAISE EXCEPTION 'one or both lessons do not exist';
    END IF;

    -- swap
    UPDATE lessons
    SET order_number = v_order_2
    WHERE id = p_lesson_id_1;

    UPDATE lessons
    SET order_number = v_order_1
    WHERE id = p_lesson_id_2;
END;
$$ LANGUAGE plpgsql;




CREATE OR REPLACE FUNCTION get_lesson_details(p_lesson_id BIGINT)
RETURNS JSONB
LANGUAGE plpgsql
AS $$
DECLARE
  v_lessons_details JSONB;
BEGIN
  SELECT jsonb_agg(
    jsonb_build_object(
      'id', comp.id,
      'image_url', comp.image_url,
      'text_content', comp.text_content,
      'order_number', comp.order_number,
      'type', comp.type,
      'lesson_id', comp.lesson_id,
      'quiz_id', comp.quiz_id
    )
    ORDER BY comp.order_number ASC
  ) INTO v_lessons_details
  FROM components comp
  WHERE comp.lesson_id = p_lesson_id;

  RETURN COALESCE(v_lessons_details, '[]'::jsonb);
END
$$;

