class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, std_id, course, marks):
        super().__init__(name, age)
        self.std_id = std_id
        self.course = course
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 60:
            return "B"
        else:
            return "C"

    def display_student(self):
        self.display_info()
        print("ID:", self.std_id)
        print("Course:", self.course)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())


class GraduateStudent(Student):
    def __init__(self, name, age, std_id, course, marks, research_topic):
        super().__init__(name, age, std_id, course, marks)
        self.research_topic = research_topic

    def display_research(self):
        self.display_student()
        print("Research Topic:", self.research_topic)