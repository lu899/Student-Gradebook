import tabulate, json
from Student import Student

subjects = ["Math", "English", "Kiswahili", "Science", "SST", "CRE"]
filename = "GradeBook/students.json"

class GradeBook():
    def __init__(self):
        try:
            self.students = loaddata(filename)
        except FileNotFoundError:
            self.students = []

    def add_student(self):
        name = input("Enter student name: ")
        student = Student(name)

        for s in subjects:
            grade = int(input(f"Enter {s} grade: "))
            student.add_grade(grade)
        
        s_data = (name, student.grades)
        self.students.append(s_data)

        try:
            with open(filename, "w") as file:
                json.dump(self.students, file, indent=4)
            print("Student added successfully!!")
        except IOError as e:
            print(f"Error writing to file: {e}")

    def get_saverage(self):
        name = input("Enter student name: ")
        s = Student(name)
        
        for students in self.students:
            n, grades = students
            if n.lower() == name.lower():
                print(f"{name}'s Mean: {sum(grades) / 7 :.2f}")
                found = True
                break
            else:
                found = False
        
        if not found:
            print(f"{name} not found!!")
    
    def get_average(self):
        total = 0
        for v in self.students:
            _, grades = v
            total += sum(grades) / 7
        
        return round(total / len(self.students), 2)

    def get_subject_avg(self, index):
        total = 0
        for s in self.students:
            _, grades = s
            total += grades[index]
        
        return round(total / len(self.students), 2)
    
    def display_all(self):
        table = []
        header = ["Students", *subjects, "Mean"]
        for k in self.students:
            s = Student(k[0])
            s.grades = k[1]
            table.append([k[0], *k[1], s.get_average()])
        
        table_str = tabulate.tabulate(table, headers=header, tablefmt="grid")
        print(table_str)
         
        table_width = len(table_str.splitlines()[0])
        footer_line = "+" + "-" * (table_width - 2) + "+"
        
        footer_content = f"| Class Mean | {self.get_subject_avg(0)}   | {self.get_subject_avg(1)}     | {self.get_subject_avg(2)}        | {self.get_subject_avg(3)}      | {self.get_subject_avg(4)}  | {self.get_subject_avg(5)}  | {self.get_average():<7.2f}|"
        
        if len(footer_content) < table_width:
            footer_content = footer_content.ljust(table_width - 1) + "|"
        else:
            footer_content = footer_content[:table_width-1] + "|"
            
        print(footer_line)
        print(footer_content)
        print(footer_line)

def loaddata(filename):
    with open(filename, "r") as file:
        data = json.load(file)
    return data
        