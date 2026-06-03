from PyQt6.QtSql import QSqlDatabase, QSqlQuery
from PyQt6.QtCore import Qt
import os

class Database:
    def __init__(self, db_name="courses.db"):
        self.db_name = db_name
        self.connection = self.create_connection()

    def create_connection(self):
        db = QSqlDatabase.addDatabase("QSQLITE")
        db.setDatabaseName(self.db_name)
        if not db.open():
            print("Unable to open the database.")
            return None
        return db

    def get_courses(self):
        query = QSqlQuery()
        query.prepare("SELECT name, instructor, duration, rating, description FROM courses")
        query.exec()

        courses = []
        while query.next():
            course = {
                "name": query.value(0),
                "instructor": query.value(1),
                "duration": query.value(2),
                "rating": query.value(3),
                "description": query.value(4)
            }
            courses.append(course)
        return courses

    def get_users(self):
        query = QSqlQuery()
        query.prepare("SELECT username, email FROM users")
        query.exec()

        users = []
        while query.next():
            user = {
                "username": query.value(0),
                "email": query.value(1)
            }
            users.append(user)
        return users

    def close_connection(self):
        if self.connection:
            self.connection.close()