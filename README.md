
## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up PostgreSQL database named 'hw_6' with user 'postgres' and password 'postgres'

3. Run database migrations:
   ```bash
   alembic upgrade head
   ```

4. Seed the database with sample data:
   ```bash
   python seed.py
   ```

5. Run query tests:
   ```bash
   python test_queries.py
   ```

## Database Schema

- **Groups**: Student groups
- **Students**: Students belonging to groups
- **Teachers**: Teachers who teach subjects
- **Subjects**: Subjects taught by teachers
- **Grades**: Grades received by students for subjects with dates

## Query Functions

The `my_select.py` file contains 10 query functions:

1. `select_1()`: 5 students with highest average grade
2. `select_2(subject_id)`: Student with highest average grade in a subject
3. `select_3(subject_id)`: Average grade in groups for a subject
4. `select_4()`: Average grade on the stream
5. `select_5(teacher_id)`: Courses taught by a teacher
6. `select_6(group_id)`: Students in a group
7. `select_7(group_id, subject_id)`: Grades of students in a group for a subject
8. `select_8(teacher_id)`: Average grade given by a teacher
9. `select_9(student_id)`: Courses attended by a student
10. `select_10(student_id, teacher_id)`: Courses a student attends taught by a teacher

## Requirements

- Python 3.8+
- PostgreSQL
- SQLAlchemy
- Alembic
- Faker
- psycopg2-binary
