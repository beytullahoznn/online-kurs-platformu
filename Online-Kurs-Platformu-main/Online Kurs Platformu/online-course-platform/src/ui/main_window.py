from PyQt6.QtWidgets import QMainWindow, QGridLayout, QWidget, QScrollArea, QLabel, QPushButton
from PyQt6.QtCore import Qt
from .course_card import CourseCard

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Online Course Platform")
        self.setGeometry(100, 100, 1200, 800)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.layout = QGridLayout()
        self.central_widget.setLayout(self.layout)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.layout.addWidget(self.scroll_area, 0, 0, 1, 1)

        self.scroll_area_content = QWidget()
        self.scroll_area.setWidget(self.scroll_area_content)

        self.grid_layout = QGridLayout(self.scroll_area_content)
        self.populate_courses()

    def populate_courses(self):
        # Sample data for courses
        courses = [
            {"name": "Python for Beginners", "instructor": "John Doe", "duration": "4 weeks", "rating": 4.5, "description": "Learn the basics of Python programming."},
            {"name": "Data Science with Python", "instructor": "Jane Smith", "duration": "6 weeks", "rating": 4.8, "description": "Dive into data analysis and visualization."},
            {"name": "Web Development Bootcamp", "instructor": "Emily Johnson", "duration": "8 weeks", "rating": 4.7, "description": "Build modern web applications."},
            # Add more courses as needed
        ]

        for i, course in enumerate(courses):
            card = CourseCard(course["name"], course["instructor"], course["duration"], course["rating"], course["description"])
            self.grid_layout.addWidget(card, i // 3, i % 3)

        self.grid_layout.setAlignment(Qt.AlignmentFlag.AlignTop)