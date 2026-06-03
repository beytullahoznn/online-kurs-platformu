class Course:
    def __init__(self, name, instructor, duration, rating, description):
        self.name = name
        self.instructor = instructor
        self.duration = duration
        self.rating = rating
        self.description = description

    def __repr__(self):
        return f"Course(name={self.name}, instructor={self.instructor}, duration={self.duration}, rating={self.rating})"