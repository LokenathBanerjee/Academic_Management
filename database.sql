-- Create a separate database; existing projects are unaffected.
CREATE DATABASE IF NOT EXISTS academic_lite;
USE academic_lite;
CREATE TABLE IF NOT EXISTS departments (department VARCHAR(50) PRIMARY KEY);
CREATE TABLE IF NOT EXISTS students (student_id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, email VARCHAR(150) NOT NULL UNIQUE, department VARCHAR(50) NOT NULL, FOREIGN KEY (department) REFERENCES departments(department));
CREATE TABLE IF NOT EXISTS courses (course_id INT AUTO_INCREMENT PRIMARY KEY, course_name VARCHAR(100) NOT NULL UNIQUE, credits INT NOT NULL CHECK(credits BETWEEN 1 AND 10));
CREATE TABLE IF NOT EXISTS enrollments (enrollment_id INT AUTO_INCREMENT PRIMARY KEY, student_id INT NOT NULL, course_id INT NOT NULL, UNIQUE(student_id,course_id), FOREIGN KEY(student_id) REFERENCES students(student_id) ON DELETE CASCADE, FOREIGN KEY(course_id) REFERENCES courses(course_id) ON DELETE CASCADE);
CREATE TABLE IF NOT EXISTS attendance (attendance_id INT AUTO_INCREMENT PRIMARY KEY, enrollment_id INT NOT NULL, attendance_date DATE NOT NULL, status ENUM('Present','Absent') NOT NULL, UNIQUE(enrollment_id,attendance_date), FOREIGN KEY(enrollment_id) REFERENCES enrollments(enrollment_id) ON DELETE CASCADE);
CREATE TABLE IF NOT EXISTS results (result_id INT AUTO_INCREMENT PRIMARY KEY, enrollment_id INT NOT NULL UNIQUE, marks DECIMAL(5,2) NOT NULL CHECK(marks BETWEEN 0 AND 100), FOREIGN KEY(enrollment_id) REFERENCES enrollments(enrollment_id) ON DELETE CASCADE);
