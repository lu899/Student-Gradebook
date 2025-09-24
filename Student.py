class Student():
    def __init__(self, name):
        self.name = name
        self.grades = []
    
    def add_grade(self, grade):
        self.grades.append(grade)
    
    def get_average(self):
        return round(sum(self.grades) / len(self.grades), 2)
    
    def __eq__(self, other):
        if isinstance(other, Student):
            return  self.name.lower() == other.name.lower()
        return NotImplemented
    
    def __hash__(self):
        return hash((self.name))