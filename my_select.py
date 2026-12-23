from sqlalchemy import func, desc

from connect_db import session
from models import Student, Grade, Group, Subject, Teacher


def select_1():
    return (
        session.query(Student.fullname, func.round(func.avg(Grade.grade), 2).label("avg_grade"))
        .select_from(Grade)
        .join(Student)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(5)
        .all()
    )

def select_2():
    return(
        session.query(Student.id, Student.fullname, func.round(func.avg(Grade.grade), 2).label('avg_grade'))
        .select_from(Grade)
        .join(Student)
        .filter(Grade.subject_id == 3)
        .group_by(Student.id, Student.fullname)
        .order_by(desc('avg_grade'))
        .limit(1)
        .all()
    )

def select_3():
    return(
        session.query(Group.id, Group.name, func.round(func.avg(Grade.grade), 2).label('avg_grade'))
        .select_from(Grade)
        .join(Student)
        .join(Group)
        .filter(Grade.subject_id == 3)
        .group_by(Group.id, Group.name)
        .order_by(desc('avg_grade'))
        .all()
    )

def select_4():
    return(
        session.query(func.round(func.avg(Grade.grade), 2).label('avg_grade'))
        .select_from(Grade)
        .scalar()
    )

def select_5():
    return(
        session.query(Subject.id, Subject.name)
        .filter(Subject.teacher_id == 1)
        .all()
    )

def select_6():
    return(
        session.query(Student.id, Student.fullname)
        .filter(Student.group_id == 1)
        .all()
    )

def select_7():
    return(
        session.query(Student.fullname, Grade.grade, Grade.date_received)
        .select_from(Grade)
        .join(Student)
        .filter(Grade.subject_id == 3, Student.group_id == 1)
        .all()
    )

def select_8():
    return(
        session.query(func.round(func.avg(Grade.grade), 2).label('avg_grade'))
        .select_from(Grade)
        .join(Subject)
        .filter(Subject.teacher_id   == 1)
        .scalar()
    )

def select_9():
    return(
        session.query(Subject.id, Subject.name)
        .join(Grade)
        .filter(Grade.student_id == 1)
        .distinct()
        .all()
    )

def select_10():
    return(
        session.query(Subject.id, Subject.name)
        .join(Grade)
        .filter(Grade.student_id == 1, Subject.teacher_id == 2)
        .distinct()
        .all()
    )

if __name__ == "__main__":
    for i in range(1, 11):
        print(f"select_{i}:", globals()[f"select_{i}"]())
