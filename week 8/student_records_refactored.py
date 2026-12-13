# =============================================================================
# Student Record Management System - Refactored
# Programming Fundamentals with Python - Week 8 Refactoring Exercise
#
# An object-oriented version of student_records_fixed.py. The menu, the
# output and the CSV file are the same. The code is organised into classes and searching uses a binary search
# =============================================================================

import csv


class Student:
    """One student record from the CSV file."""

    def __init__(self, student_id, student_name, major, gpa, total_credits):
        """Store the student's details, cleaning up spaces and letter case."""
        self.student_id = student_id.strip().upper()
        self.student_name = student_name.strip()
        self.major = major.strip()
        self.gpa = float(gpa)
        self.total_credits = int(total_credits)

    def __str__(self):
        """Return the student as one row of the student table."""
        return (
            f"{self.student_id:<12}"
            f"{self.student_name:<22}"
            f"{self.major:<24}"
            f"{self.gpa:<6.2f}"
            f"{self.total_credits}"
        )

    def describe(self):
        """Return the student's details as labelled lines for a search result."""
        return (
            f"  Student ID    : {self.student_id}\n"
            f"  Student Name  : {self.student_name}\n"
            f"  Major         : {self.major}\n"
            f"  GPA           : {self.gpa:.2f}\n"
            f"  Total Credits : {self.total_credits}"
        )


class GraduateStudent(Student):
    """A graduate student, who also has a thesis topic."""

    def __init__(self, student_id, student_name, major, gpa, total_credits, thesis_topic):
        """Store the usual student details plus the thesis topic."""
        super().__init__(student_id, student_name, major, gpa, total_credits)
        self.thesis_topic = thesis_topic.strip()

    def describe(self):
        """Return the student's details with the thesis topic added."""
        return super().describe() + f"\n  Thesis Topic  : {self.thesis_topic}"


class StudentRoster:
    """Manages the list of students and the menu actions."""

    def __init__(self):
        """Start with no students and no file loaded."""
        self.students = []
        self.students_by_id = []
        self.csv_loaded = False
        self.filename = ""

    def load_csv(self, filename):
        """Load students from a CSV file, replacing any students loaded before."""
        new_students = []
        try:
            with open(filename, newline="") as csv_file:
                csv_reader = csv.DictReader(csv_file)
                for row in csv_reader:
                    try:
                        new_students.append(self.create_student(row))
                    except (KeyError, ValueError, AttributeError):
                        print(f"Skipping a row with an unexpected format: {row}")
        except FileNotFoundError:
            print()
            print(f"Error: the file '{filename}' was not found. Please check the name and try again.")
            return

        self.students = new_students
        #binary search needs the students in order of ID
        self.students_by_id = sorted(new_students, key=lambda student: student.student_id)
        self.csv_loaded = True
        self.filename = filename

        print()
        print(f"Success! {len(self.students)} student record(s) loaded from '{self.filename}'.")

    def create_student(self, row):
        """Build a Student (or GraduateStudent if a thesis topic is given) from one CSV row."""
        thesis_topic = row.get("ThesisTopic")
        if thesis_topic:
            return GraduateStudent(row["StudentID"], row["StudentName"], row["Major"],
                                   row["GPA"], row["TotalCredits"], thesis_topic)
        return Student(row["StudentID"], row["StudentName"], row["Major"],
                       row["GPA"], row["TotalCredits"])

    def list_students(self):
        """Print every loaded student in a numbered table."""
        print()
        print("-" * 80)
        print(f"{'#':<5} {'Student ID':<12} {'Student Name':<22} {'Major':<24} {'GPA':<6} {'Credits'}")
        print("-" * 82)

        row_number = 1
        for student in self.students:
            print(f"{row_number:<5}{student}")
            row_number = row_number + 1

        print("-" * 82)
        print(f"Total records: {len(self.students)}")

    def search_by_id(self, search_id):
        """Return the student with the given ID using a binary search, or None if not found."""
        target_id = search_id.strip().upper()
        low = 0
        high = len(self.students_by_id) - 1

        #keep halving the search range until it is empty
        while low <= high:
            middle = (low + high) // 2
            middle_id = self.students_by_id[middle].student_id
            if middle_id == target_id:
                return self.students_by_id[middle]
            elif middle_id < target_id:
                low = middle + 1    #the target can only be in the upper half
            else:
                high = middle - 1   #the target can only be in the lower half

        return None

    def show_search_result(self, search_id):
        """Search for a student and print the record or a not-found message."""
        found_student = self.search_by_id(search_id)
        print()
        if found_student is None:
            print(f"No student found with ID '{search_id}'.")
        else:
            print("Student found!")
            print("-" * 40)
            print(found_student.describe())
            print("-" * 40)

    def print_menu(self):
        """Print the list of menu options."""
        print()
        print("Please select an option:")
        print("  1. Read CSV")
        print("  2. List CSV Contents")
        print("  3. Search for Student by ID")
        print("  4. Exit")
        print()

    def print_no_data_message(self):
        """Tell the user to load a CSV file first."""
        print()
        print("No data loaded. Please use Option 1 to read a CSV file first.")

    def run(self):
        """Show the menu and carry out the user's choices until they exit."""
        print("=" * 60)
        print("   Student Record Management System")
        print("=" * 60)

        while True:
            self.print_menu()
            menu_choice = input("Enter your choice (1-4): ").strip()

            if menu_choice == "1":
                filename = input("Enter the CSV filename (e.g., students.csv): ").strip()
                self.load_csv(filename)

            elif menu_choice == "2":
                if self.csv_loaded:
                    self.list_students()
                else:
                    self.print_no_data_message()

            elif menu_choice == "3":
                if self.csv_loaded:
                    search_id = input("Enter the Student ID to search for: ").strip()
                    self.show_search_result(search_id)
                else:
                    self.print_no_data_message()

            elif menu_choice == "4":
                print()
                print("Thank you for using the Student Record Management System. Goodbye!")
                break

            else:
                print()
                print(f"'{menu_choice}' is not a valid option. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    roster = StudentRoster()
    roster.run()
