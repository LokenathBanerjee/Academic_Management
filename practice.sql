USE academic_lite;

SELECT e.enrollment_id, s.name, s.department, c.course_name
FROM enrollments e JOIN students s USING(student_id) JOIN courses c USING(course_id)
ORDER BY s.name, c.course_name;

SELECT e.enrollment_id,s.name,c.course_name,COUNT(a.attendance_id) AS sessions,
ROUND(100*SUM(CASE WHEN a.status='Present' THEN 1 ELSE 0 END)/NULLIF(COUNT(a.attendance_id),0),2) AS attendance_pct
FROM enrollments e JOIN students s USING(student_id) JOIN courses c USING(course_id)
LEFT JOIN attendance a USING(enrollment_id) GROUP BY e.enrollment_id,s.name,c.course_name;

SELECT e.enrollment_id,s.name,c.course_name,r.marks,
CASE WHEN r.marks>=90 THEN 'A+' WHEN r.marks>=80 THEN 'A' WHEN r.marks>=60 THEN 'B' WHEN r.marks>=40 THEN 'C' ELSE 'F' END AS grade
FROM results r JOIN enrollments e USING(enrollment_id) JOIN students s USING(student_id) JOIN courses c USING(course_id);

SELECT s.student_id,s.name,ROUND(AVG(r.marks),2) AS average_marks,
DENSE_RANK() OVER (ORDER BY AVG(r.marks) DESC) AS student_rank
FROM students s JOIN enrollments e USING(student_id) JOIN results r USING(enrollment_id)
GROUP BY s.student_id,s.name ORDER BY student_rank,s.name;

SELECT s.department,ROUND(AVG(r.marks),2) AS average_marks
FROM students s JOIN enrollments e USING(student_id) JOIN results r USING(enrollment_id) GROUP BY s.department;

SELECT * FROM students WHERE department = 'CSE';

SELECT course_id,COUNT(*) FROM enrollments GROUP BY course_id HAVING COUNT(*) > 1;
