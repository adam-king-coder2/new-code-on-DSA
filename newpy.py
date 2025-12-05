class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []   # Data Structure: List

    def add_score(self, score):
        self.scores.append(score)  # Algorithm: Insert

    def average(self):
        if len(self.scores) == 0:
            return 0
        return sum(self.scores) / len(self.scores)


class ClassRoom:
    def __init__(self):
        self.students = {}   # Data Structure: Dictionary

    def add_student(self, name):
        self.students[name] = Student(name)

    def add_score(self, name, score):
        if name in self.students:
            self.students[name].add_score(score)

    def top_student(self):
        top_name = None
        top_avg = 0

        for student in self.students.values():   # Algorithm: Search
            avg = student.average()
            if avg > top_avg:
                top_avg = avg
                top_name = student.name

        return top_name, top_avg


# -------- MAIN PROGRAM --------

classroom = ClassRoom()

classroom.add_student("Adam")
classroom.add_student("Sara")
classroom.add_student("Lina")

classroom.add_score("Adam", 85)
classroom.add_score("Adam", 90)

classroom.add_score("Sara", 78)
classroom.add_score("Sara", 88)

classroom.add_score("Lina", 95)
classroom.add_score("Lina", 92)

top_name, top_avg = classroom.top_student()

print("Top Student:", top_name)
print("Average Score:", top_avg)



# about this code 
#“This program uses Object-Oriented Programming to model students and a classroom as objects. It uses data structures like lists to store scores and dictionaries to store students efficiently. I also implemented algorithms for inserting data, searching for the top student, and calculating averages.”
