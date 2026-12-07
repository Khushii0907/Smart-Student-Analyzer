class Student:
    def __init__(self, roll_no, name, age):
        self.__roll_no = roll_no
        self.__name = name
        self.__age = age

    def get_roll_no(self):
        return self.__roll_no

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def display(self):
        print(f"Roll No: {self.__roll_no}")
        print(f"Name: {self.__name}")
        print(f"Age: {self.__age}")


class UGStudent(Student):
    def __init__(self, roll_no, name, age, branch):
        super().__init__(roll_no, name, age)
        self.branch = branch

    def display(self):
        super().display()
        print(f"Branch: {self.branch}")

    def student_type(self):
        return "Undergraduate Student"