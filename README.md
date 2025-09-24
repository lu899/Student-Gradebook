# Student GradeBook

A simple command-line Student GradeBook application in Python for managing student grades, calculating averages, and displaying tabulated results.

## Features
- Add new students and their grades for six subjects
- Calculate individual student mean
- Calculate class mean and subject averages
- Display all students and their grades in a formatted table
- Persistent storage using JSON

## Subjects
- Math
- English
- Kiswahili
- Science
- SST
- CRE

## File Structure
```
GradeBook/
├── GradeBook.py        # Main GradeBook class and logic
├── Student.py          # Student class
├── main.py             # Entry point for running the app
├── students.json       # Data file for storing students and grades
```

## Getting Started
### Prerequisites
- Python 3.x
- `tabulate` library (install with `pip install tabulate`)

### Usage
1. Clone or download the repository.
2. Ensure all files are in the same directory.
3. Run the application:
   ```
   python main.py
   ```
4. Follow the on-screen menu to add students, view averages, and display all records.

### Example Menu
```
************* Student GradeBook *************

1. Add Student
2. Get Student average
3. Get Total Average
4. Display All
5. Exit
```

## Data Persistence
- All student data is saved in `students.json`.
- Grades are stored as lists for each student.

## Output Example
```
+-----------+-------+---------+------------+----------+-------+-------+-------+
| Students  | Math  | English | Kiswahili  | Science  | SST   | CRE   | Mean  |
+===========+=======+=========+============+==========+=======+=======+=======+
| John      | 87    | 89      | 67         | 98       | 67    | 89    | 82.83 |
| Mary      | 87    | 89      | 63         | 64       | 43    | 53    | 66.50 |
| ...       | ...   | ...     | ...        | ...      | ...   | ...   | ...   |
+-----------+-------+---------+------------+----------+-------+-------+-------+
| Class Mean| 87.5  | 85.75   | 66.5       | 83.5     | 56.25 | 75.5  | 74.17 |
+-----------+-------+---------+------------+----------+-------+-------+-------+
```

## Extending
- You can add more subjects by editing the `subjects` list in `GradeBook.py`.
- The code is modular for easy extension and maintenance.

## License
This project is open source and free to use for educational purposes.
