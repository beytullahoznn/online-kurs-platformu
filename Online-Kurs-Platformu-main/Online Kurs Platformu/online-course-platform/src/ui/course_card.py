from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPalette, QColor

class CourseCard(QWidget):
    def __init__(self, course_name, instructor, duration, rating, description, parent=None):
        super().__init__(parent)
        self.setFixedSize(300, 400)
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                border-radius: 10px;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
                padding: 10px;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)

        self.init_ui(course_name, instructor, duration, rating, description)

    def init_ui(self, course_name, instructor, duration, rating, description):
        layout = QVBoxLayout()

        name_label = QLabel(course_name)
        name_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(name_label, alignment=Qt.AlignmentFlag.AlignTop)

        instructor_label = QLabel(f"Instructor: {instructor}")
        layout.addWidget(instructor_label)

        duration_label = QLabel(f"Duration: {duration}")
        layout.addWidget(duration_label)

        rating_label = QLabel(f"Rating: {'★' * rating}{'☆' * (5 - rating)}")
        layout.addWidget(rating_label)

        description_label = QLabel(description)
        description_label.setWordWrap(True)
        layout.addWidget(description_label)

        register_button = QPushButton("Register")
        layout.addWidget(register_button, alignment=Qt.AlignmentFlag.AlignBottom)

        self.setLayout(layout)