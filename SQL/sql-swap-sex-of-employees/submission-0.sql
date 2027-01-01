-- Write your query below
UPDATE salary SET sex = CASE sex WHEN 'm' THEN 'f' ELSE 'm' END;
SELECT * FROM salary ORDER BY id;



