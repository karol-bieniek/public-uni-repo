-- =========================
-- INIT ACHIEVEMENTS (CALL AFTER REGISTER)
-- =========================
CREATE OR REPLACE FUNCTION init_account_achievements(p_account_id BIGINT)
RETURNS VOID AS
$$
BEGIN
    INSERT INTO account_achievement (
        account_id,
        achievement_id,
        metric_val,
        status,
        unlocked_at
    )
    SELECT
        p_account_id,
        id,
        0,
        CASE
            WHEN required_val = 0 THEN 'UNLOCKED'
            ELSE 'LOCKED'
        END,
        CASE
            WHEN required_val = 0 THEN CURRENT_TIMESTAMP
            ELSE NULL
        END
    FROM achievement;
END;
$$ LANGUAGE plpgsql;

-- =========================
-- ADD PROGRESS
-- =========================
CREATE OR REPLACE FUNCTION add_achievement_metric(
    p_account_id BIGINT,
    p_achievement_id BIGINT,
    p_delta INT
)
RETURNS VOID AS
$$
DECLARE
    v_required INT;
BEGIN

    SELECT required_val
    INTO v_required
    FROM achievement
    WHERE id = p_achievement_id;

    INSERT INTO account_achievement (
        account_id,
        achievement_id,
        metric_val,
        status,
        unlocked_at
    )
    VALUES (
        p_account_id,
        p_achievement_id,
        p_delta,
        CASE
            WHEN p_delta >= v_required THEN 'UNLOCKED'
            ELSE 'IN_PROGRESS'
        END,
        CASE
            WHEN p_delta >= v_required THEN CURRENT_TIMESTAMP
            ELSE NULL
        END
    )
    ON CONFLICT (account_id, achievement_id)
    DO UPDATE SET
        metric_val = account_achievement.metric_val + p_delta,

        status = CASE
            WHEN account_achievement.metric_val + p_delta >= v_required
                THEN 'UNLOCKED'
            WHEN account_achievement.status = 'UNLOCKED'
                THEN 'UNLOCKED'
            ELSE 'IN_PROGRESS'
        END,

        unlocked_at = CASE
            WHEN account_achievement.metric_val + p_delta >= v_required
                 AND account_achievement.status != 'UNLOCKED'
                THEN CURRENT_TIMESTAMP
            ELSE account_achievement.unlocked_at
        END;

END;
$$ LANGUAGE plpgsql;

-- =========================
-- FORCE UNLOCK
-- =========================
CREATE OR REPLACE FUNCTION unlock_achievement(
    p_account_id BIGINT,
    p_achievement_id BIGINT
)
RETURNS VOID AS
$$
BEGIN
    INSERT INTO account_achievement (
        account_id,
        achievement_id,
        metric_val,
        status,
        unlocked_at
    )
    VALUES (
        p_account_id,
        p_achievement_id,
        100,
        'UNLOCKED',
        CURRENT_TIMESTAMP
    )
    ON CONFLICT (account_id, achievement_id)
    DO UPDATE SET
        metric_val = 100,
        status = 'UNLOCKED',
        unlocked_at = COALESCE(account_achievement.unlocked_at, CURRENT_TIMESTAMP);
END;
$$ LANGUAGE plpgsql;

-- =========================
-- GET USER ACHIEVEMENTS
-- =========================
CREATE OR REPLACE FUNCTION get_account_achievements(p_account_id BIGINT)
RETURNS TABLE (
    achievement_id BIGINT,
    name VARCHAR,
    description TEXT,
    required_val INT,
    status achievement_status_enum,
    metric_val INT,
    unlocked_at TIMESTAMP
)
AS
$$
BEGIN
    RETURN QUERY
    SELECT
        a.id,
        a.name,
        a.description,
        a.required_val,
        COALESCE(aa.status, 'LOCKED'::achievement_status_enum),
        COALESCE(aa.metric_val, 0),
        aa.unlocked_at
    FROM achievement a
    LEFT JOIN account_achievement aa
        ON aa.achievement_id = a.id
        AND aa.account_id = p_account_id
    ORDER BY a.id;
END;
$$ LANGUAGE plpgsql;