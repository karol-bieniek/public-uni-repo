CREATE OR REPLACE FUNCTION add_answer(
  p_answer VARCHAR,
  p_question_id BIGINT,
  p_is_correct BOOLEAN
)
RETURNS BIGINT AS
$$
DECLARE
  v_answer_id BIGINT;
  v_question_type quiz_enum;
  v_final_is_correct BOOLEAN;
  v_existing_count INT;
BEGIN

  SELECT type INTO v_question_type
  FROM quiz_question
  WHERE quiz_question.id = p_question_id;

  IF v_question_type = 'TEXT' THEN
    SELECT COUNT(*) INTO v_existing_count
    FROM quiz_answer
    WHERE quiz_answer.question_id = p_question_id;

    IF v_existing_count >= 1 THEN
      RETURN NULL;
    END IF;

    v_final_is_correct := NULL;
    
  ELSIF v_question_type = 'SINGLE' THEN
    -- If the new answer is set to true, clear any previous true answers
    IF p_is_correct = TRUE THEN
      UPDATE quiz_answer
      SET is_correct = FALSE
      WHERE quiz_answer.question_id = p_question_id;
    END IF;
    v_final_is_correct := p_is_correct;
    
  ELSE
    v_final_is_correct := p_is_correct;
  END IF;

  INSERT INTO quiz_answer (answer, question_id, is_correct)
  VALUES (p_answer, p_question_id, v_final_is_correct)
  RETURNING quiz_answer.id INTO v_answer_id;

  RETURN v_answer_id;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION get_users_quizes(
    user_id INT
)
RETURNS JSONB AS
$$
BEGIN
    RETURN (
        SELECT jsonb_agg(
            jsonb_build_object(
                'quiz_id', q.id,
                'quiz_title', q.title)
        ) FROM quiz q
        JOIN student_quiz sq ON q.id = sq.quiz_id
        JOIN student_lesson sl ON sq.student_lesson_id = sl.id
        JOIN student_courses sc ON sl.student_courses_id = sc.id
        WHERE sc.student_id = user_id
    );
END;
$$ LANGUAGE plpgsql;


CREATE OR REPLACE FUNCTION get_quiz_details(
    quiz_id INT
)
RETURNS JSONB AS
$$
BEGIN
    RETURN (
        SELECT jsonb_build_object(
            'id', q.id,
            'title', q.title,
            'description', q.description,
            'exp', q.exp,
            'questions', (
                SELECT jsonb_agg(
                    jsonb_build_object(
                        'id', qq.id,
                        'type', qq.type,
                        'question', qq.question
                    )
                ) FROM quiz_question qq
                WHERE qq.quiz_id = q.id
            )
        ) FROM quiz q
        WHERE q.id = quiz_id
    );
END;
$$ LANGUAGE plpgsql;  


CREATE OR REPLACE FUNCTION get_quiz_question_details(
    question_id INT
)
RETURNS JSONB AS
$$
BEGIN
    RETURN (
        SELECT jsonb_build_object(
            'id', qq.id,
            'type', qq.type,
            'question', qq.question,
            'answers', (
                SELECT jsonb_agg(
                    jsonb_build_object(
                        'id', qa.id,
                        'answer', qa.answer,
                        'is_correct', qa.is_correct
                    )
                ) FROM quiz_answer qa
                WHERE qa.question_id = qq.id
            )
        ) FROM quiz_question qq
        WHERE qq.id = question_id
    );
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION change_quiz_type(
    p_question_id BIGINT,
    p_new_type VARCHAR
)
RETURNS TABLE(id BIGINT, answer VARCHAR, is_correct BOOLEAN) AS
$$
DECLARE
    v_first_answer_id BIGINT;
    v_correct_count INT;
BEGIN
    UPDATE quiz_question
    SET type = p_new_type::quiz_enum
    WHERE quiz_question.id = p_question_id;

    -- Count how many answers are currently marked as correct
    SELECT COUNT(*) INTO v_correct_count
    FROM quiz_answer q_a
    WHERE q_a.question_id = p_question_id AND q_a.is_correct = TRUE;

    IF p_new_type = 'TEXT' THEN
        -- Only delete if there is at least 1 correct answer
        IF v_correct_count >= 1 THEN
            DELETE FROM quiz_answer
            WHERE question_id = p_question_id
              AND quiz_answer.id NOT IN (
                  SELECT q_a.id 
                  FROM quiz_answer q_a
                  WHERE q_a.question_id = p_question_id AND q_a.is_correct = TRUE
                  ORDER BY q_a.id ASC 
                  LIMIT 1
              );
        END IF;

    ELSIF p_new_type = 'SINGLE' THEN
        SELECT q_a.id INTO v_first_answer_id
        FROM quiz_answer q_a
        WHERE q_a.question_id = p_question_id
        ORDER BY q_a.id ASC
        LIMIT 1;

        IF v_correct_count = 0 THEN
            UPDATE quiz_answer
            SET is_correct = TRUE
            WHERE quiz_answer.id = v_first_answer_id;
        ELSIF v_correct_count > 1 THEN
            UPDATE quiz_answer
            SET is_correct = FALSE
            WHERE question_id = p_question_id
              AND quiz_answer.id NOT IN (
                  SELECT q_a.id 
                  FROM quiz_answer q_a
                  WHERE q_a.question_id = p_question_id AND q_a.is_correct = TRUE
                  ORDER BY q_a.id ASC 
                  LIMIT 1
              );
        END IF;
    END IF;

    RETURN QUERY 
    SELECT qa.id, qa.answer, qa.is_correct 
    FROM quiz_answer qa 
    WHERE qa.question_id = p_question_id
    ORDER BY qa.id ASC;

END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE FUNCTION switch_correct(p_answere_id BIGINT)
RETURNS VOID AS
$$
DECLARE
    v_question_id BIGINT;
    v_question_type quiz_enum;
    v_current_status BOOLEAN;
BEGIN
    -- 1. Get the question details and current answer state
    SELECT q.id, q.type, COALESCE(qa.is_correct, FALSE)
    INTO v_question_id, v_question_type, v_current_status
    FROM quiz_answer qa
    JOIN quiz_question q ON q.id = qa.question_id
    WHERE qa.id = p_answere_id;

    -- 2. If it's SINGLE mode and we are changing from FALSE to TRUE
    IF v_question_type = 'SINGLE' AND v_current_status = FALSE THEN
        -- Set all other answers for this question to false first
        UPDATE quiz_answer
        SET is_correct = FALSE
        WHERE question_id = v_question_id;
    END IF;

    -- 3. Toggle the target answer
    UPDATE quiz_answer
    SET is_correct = NOT v_current_status
    WHERE id = p_answere_id;

END;
$$ LANGUAGE plpgsql;