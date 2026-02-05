CREATE DATABASE student_project_db;
USE student_project_db;

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50),
    password VARCHAR(50)
);

INSERT INTO users (username, password) VALUES ('admin', 'admin123');

CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100),
    course VARCHAR(50),
    skills VARCHAR(255), -- New: Skill Mapping
    verification_hash VARCHAR(64), -- New: The "Blockchain" Fingerprint
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);