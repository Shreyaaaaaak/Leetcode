    # Write your MySQL query statement below
    SELECT students.student_id , students.student_name , subjects.subject_name , COUNT(Examinations.subject_name) AS attended_exams
    FROM students
    CROSS JOIN Subjects 
    LEFT JOIN examinations 
            ON Students.student_id = Examinations.student_id
            AND subjects.subject_name = Examinations.subject_name
            GROUP BY student_id , student_name , subject_name
            ORDER BY student_id , subject_name;
