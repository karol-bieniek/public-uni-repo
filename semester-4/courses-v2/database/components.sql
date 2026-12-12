CREATE OR REPLACE FUNCTION add_component(
  p_type VARCHAR,
  p_lesson_id BIGINT
)
RETURNS TABLE(component_id BIGINT, quiz_id BIGINT) AS 
$$
DECLARE
  v_component_id BIGINT;
  v_order_number INTEGER;
  v_new_quiz_id BIGINT;
BEGIN
  SELECT COALESCE(MAX(order_number), -1) + 1
  INTO v_order_number
  FROM components
  WHERE lesson_id = p_lesson_id;

  IF p_type = 'QUIZ' THEN
    INSERT INTO quiz (title, description, exp)
    VALUES ('New Quiz', 'Description', 0)
    RETURNING id INTO v_new_quiz_id;
  ELSE
    v_new_quiz_id := NULL;
  END IF;

  INSERT INTO components (type, lesson_id, order_number, quiz_id)
  VALUES (p_type::type_enum, p_lesson_id, v_order_number, v_new_quiz_id)
  RETURNING id INTO v_component_id;

  RETURN QUERY SELECT v_component_id, v_new_quiz_id; 
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION update_component(
  p_data VARCHAR,
  p_component_id BIGINT
)
RETURNS VOID AS
$$
DECLARE
  v_type type_enum;
BEGIN
  SELECT type
  INTO v_type
  FROM components
  WHERE id = p_component_id;

  IF v_type = 'IMAGE' THEN
    UPDATE components 
    SET image_url = p_data 
    WHERE id = p_component_id;

  ELSIF v_type = 'TEXT' THEN
    UPDATE components 
    SET text_content = p_data::TEXT 
    WHERE id = p_component_id;

  ELSE
    UPDATE components 
    SET quiz_id = p_data::BIGINT 
    WHERE id = p_component_id;

  END IF;
END;
$$ LANGUAGE plpgsql;


CREATE OR REPLACE FUNCTION switch_components(
    p_component_id_1 BIGINT,
    p_component_id_2 BIGINT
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
    FROM components
    WHERE id = p_component_id_1;

    -- get second lesson order
    SELECT order_number
    INTO v_order_2
    FROM components
    WHERE id = p_component_id_2;

    -- optional safety check
    IF v_order_1 IS NULL OR v_order_2 IS NULL THEN
        RAISE EXCEPTION 'one or both lessons do not exist';
    END IF;

    -- swap
    UPDATE components
    SET order_number = v_order_2
    WHERE id = p_component_id_1;

    UPDATE components
    SET order_number = v_order_1
    WHERE id = p_component_id_2;
END;
$$ LANGUAGE plpgsql;