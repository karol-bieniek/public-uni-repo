CREATE OR REPLACE FUNCTION handle_application(
    p_application_id BIGINT,
    p_new_role VARCHAR,
    p_status VARCHAR
)
RETURNS VOID AS
$$
DeCLARE
    p_account_id BIGINT;
BEGIN
UPDATE applications
    SET status = p_status::application_status_enum, decision_date = NOW()
    WHERE id = p_application_id;

    SELECT account_id INTO p_account_id
    FROM applications
    WHERE id = p_application_id;

    IF p_status = 'ACCEPTED' THEN
        UPDATE account
        SET role = p_new_role::role_enum
        WHERE id = p_account_id;
    END IF;
END;
$$ LANGUAGE plpgsql;

