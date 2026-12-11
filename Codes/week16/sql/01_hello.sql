-- 본인 DB에서 실행합니다. 재실행하면 행이 하나 더 추가됩니다.
CREATE TABLE IF NOT EXISTS lab_note (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    body text NOT NULL
);

INSERT INTO lab_note(body) VALUES ('hello PostgreSQL');
SELECT id, body FROM lab_note ORDER BY id;
