from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from faker import Faker
import random
from datetime import datetime, timedelta
from models import Base, Group, Student, Teacher, Subject, Grade

# Create engine and session
DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/hw_6"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

# Initialize Faker
fake = Faker()

# Create groups
groups = []
for i in range(3):
    group = Group(name=f'Group {i+1}')
    groups.append(group)
    session.add(group)

session.commit()

# Create teachers
teachers = []
for _ in range(random.randint(3, 5)):
    teacher = Teacher(name=fake.name())
    teachers.append(teacher)
    session.add(teacher)

session.commit()

# Create subjects
subjects = []
for _ in range(random.randint(5, 8)):
    subject = Subject(name=fake.word().capitalize(), teacher_id=random.choice(teachers).id)
    subjects.append(subject)
    session.add(subject)

session.commit()

# Create students
students = []
for _ in range(random.randint(30, 50)):
    student = Student(name=fake.name(), group_id=random.choice(groups).id)
    students.append(student)
    session.add(student)

session.commit()

# Create grades
for student in students:
    for subject in subjects:
        num_grades = random.randint(1, 20)
        for _ in range(num_grades):
            grade_value = round(random.uniform(2.0, 5.0), 1)
            date_received = fake.date_time_between(start_date='-1y', end_date='now')
            grade = Grade(
                student_id=student.id,
                subject_id=subject.id,
                grade=grade_value,
                date_received=date_received
            )
            session.add(grade)

session.commit()
session.close()
