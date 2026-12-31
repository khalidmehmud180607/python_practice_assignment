from abc import ABC, abstractmethod


# student class
class Student(ABC):
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self._student_id = student_id
        self.__email = email
        self.age = age
        self.department = department
        self.type = "Student"
        self.__marks = {}

    def __str__(self):
        return f"Name : {self.name}\nStudent ID : {self.get_student_id()}\nEmail Address : {self.get_email()}\nAge : {self.age}\nDepartment : {self.department}\nStudent Type : {self.type}"

    def add_student_marks(self, **kwargs):
        self.__marks = kwargs

    def get_marks(self):
        return self.__marks

    def get_email(self):
        return self.__email

    def set_email(self, new_email):
        self.__email = new_email

    def get_student_id(self):
        return self._student_id

    @abstractmethod
    def display_info(self):
        print(f"-----STUDENT_INFO-----\nName : {self.name}\nStudent ID : {self.get_student_id()}\nEmail Address : {self.get_email()}\nAge : {self.age}\nDepartment : {self.department}\nStudent Type : {self.type}")

    @abstractmethod
    def calculate_result(self):
        sum = 0
        sub = 0
        if len(self.__marks) > 0:
            for i in self.__marks.values():
                sum += i
                sub += 1
            average = sum / sub
            if average < 40:
                return "Fail"
            else:
                return "Pass"
        else:
            return "Error! No marks added"

    @abstractmethod
    def get_student_type(self):
        return "Student"

    @abstractmethod
    def set_student_type(self, type):
        self.type = type


# undergraduate student class
class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester
        self.type = "Undergraduate Student"

    def get_student_type(self):
        return self.type

    def display_info(self):
        print(f"-----STUDENT_INFO-----\nName : {self.name}\nStudent ID : {self.get_student_id()}\nEmail Address : {self.get_email()}\nAge : {self.age}\nDepartment : {self.department}\nSemester : {self.semester}\nStudent Type : {self.type}")

    def calculate_result(self):
        sum = 0
        sub = 0
        marks = self.get_marks()
        if len(marks) > 0:
            for i in marks.values():
                sum += i
                sub += 1
            average = sum / sub
            if average < 40:
                return "Fail"
            else:
                return "Pass"
        else:
            return "Error! No marks added"

    def set_student_type(self, type):
        self.type = type


# graduate student class
class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic
        self.type = "Graduate Student"

    def get_student_type(self):
        return self.type

    def display_info(self):
        print(f"-----STUDENT_INFO-----\nName : {self.name}\nStudent ID : {self.get_student_id()}\nEmail Address : {self.get_email()}\nAge : {self.age}\nDepartment : {self.department}\nResearch Topic : {self.research_topic}\nStudent Type : {self.type}")

    def calculate_result(self):
        sum = 0
        sub = 0
        marks = self.get_marks()
        if len(marks) > 0:
            for i in marks.values():
                sum += i
                sub += 1
            average = sum / sub
            if average < 40:
                return "Fail"
            else:
                return "Pass"
        else:
            return "Error! No marks added"

    def set_student_type(self, type):
        self.type = type


u1 = UndergraduateStudent("Rahim", "UG101", "rahim@mail.com", 20, "CSE", "4th")
u1.add_student_marks(math=75, python=82, oop=68)

g1 = GraduateStudent("Karim", "GR201", "karim@mail.com", 24, "CSE", "Machine Learning")
g1.add_student_marks(thesis=88, algorithms=35)

for s in [u1, g1]:
    s.display_info()
    print("Type :", s.get_student_type())
    print("Result :", s.calculate_result())
    print()