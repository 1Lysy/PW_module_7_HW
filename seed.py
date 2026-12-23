from datetime import datetime
from random import randint

from faker import Faker

from connect_db import session 
from models import Group, Student, Teacher, Subject, Grade

NUMBER_STUDENTS = 40
NUMBER_GROUPS = 3
NUMBER_TEACHERS = 5
NUMBER_GRADES = 15

SUBJECT_NAMES = ["Математика", "Фізика", "Хімія", "Біологія",
                 "Історія", "Інформатика", "Англійська", "Географія"]

fake = Faker()

def seed():
    groups = [Group(name = f'Група {i}') for i in range(1, NUMBER_GROUPS + 1)]
    teachers = [Teacher(fullname = fake.name()) for _ in range(NUMBER_TEACHERS)]
    session.add_all(groups)
    session.add_all(teachers)
    session.commit()

    students = [Student(fullname = fake.name(), group_id = choice_id(groups)) for _ in range(NUMBER_STUDENTS)]
    subjects = [Subject(name = name, teacher_id = choice_id(teachers)) for name in SUBJECT_NAMES]
    session.add_all(students)
    session.add_all(subjects)
    session.commit()

    for student in students:
        for _ in range(NUMBER_GRADES):
            grade = Grade(
                student_id = student.id,
                subject_id = subjects[randint(0, len(subjects) - 1)].id,
                grade = randint(1, 5),
                date_received = datetime(2026, randint(1, 12), randint(1, 28)).date()
            )
            session.add(grade)
    session.commit()

def choice_id(objects):
    return objects[randint(0, len(objects) - 1)].id


if __name__ == "__main__":
    seed()