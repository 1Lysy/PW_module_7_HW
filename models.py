from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Group(Base):
    __tablename__ = 'groups'
    id = Column(Integer, primary_key = True)
    name = Column(String(30), unique = True, nullable = False)

class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key = True)
    fullname = Column(String(150), nullable = False)
    group_id = Column(Integer, ForeignKey('groups.id', ondelete = 'SET NULL'))
    group = relationship('Group', backref = 'students')

class Teacher(Base):
    __tablename__ = 'teachers'
    id = Column(Integer, primary_key = True)
    fullname = Column(String(150), nullable = False)

class Subject(Base):
    __tablename__ = 'subjects'
    id = Column(Integer, primary_key = True)
    name = Column(String(100), nullable = False)
    teacher_id = Column(Integer, ForeignKey('teachers.id', ondelete = 'SET NULL'))
    teacher = relationship('Teacher', backref = 'subjects')

class Grade(Base):
    __tablename__ = 'grades'
    id = Column(Integer, primary_key = True)
    student_id = Column(Integer, ForeignKey('students.id', ondelete = 'CASCADE'), nullable = False)
    subject_id = Column(Integer, ForeignKey('subjects.id', ondelete = 'CASCADE'), nullable = False)
    grade = Column(Integer, nullable=False)
    date_received = Column(Date, nullable = False)
    student = relationship('Student', backref = 'grades')
    subject = relationship('Subject', backref = 'grades')