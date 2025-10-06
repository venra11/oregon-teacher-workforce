-- Oregon Teacher Workforce Database Schema
CREATE TABLE IF NOT EXISTS districts (
    district_id VARCHAR(20) PRIMARY KEY,
    district_name VARCHAR(255),
    county VARCHAR(100),
    total_schools INTEGER,
    total_students INTEGER,
    total_teachers_fte DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS schools (
    school_id VARCHAR(20) PRIMARY KEY,
    district_id VARCHAR(20),
    school_name VARCHAR(255),
    school_type VARCHAR(50),
    charter_flag BOOLEAN,
    grade_low VARCHAR(5),
    grade_high VARCHAR(5),
    city VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS teacher_staffing (
    id SERIAL PRIMARY KEY,
    school_id VARCHAR(20),
    academic_year VARCHAR(10),
    teachers_fte DECIMAL(10,2),
    student_teacher_ratio DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
