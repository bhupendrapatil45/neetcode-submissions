-- Write your query below
SELECT e.student_id, e.exam_id, e.score
FROM exam_results e
JOIN (
    SELECT student_id, MAX(score) AS score
    FROM exam_results
    GROUP BY student_id
) m ON e.student_id = m.student_id
AND e.score = m.score
WHERE e.exam_id = (
    SELECT MIN(exam_id)
    FROM exam_results x
    WHERE x.student_id = e.student_id
    AND x.score = e.score
)
ORDER BY e.student_id;