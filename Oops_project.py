"""Manage student records from the command line and export them to CSV.

OOP pillar      	Where to look
----------          -----------------
Abstraction     	StudentManagementBase uses @abstractmethod to define the four operations every implementation must provide.
Inheritance	        StudentManagementSystem inherits from StudentManagementBase and implements those four methods.
Encapsulation	    __students holds the records inside the manager. The menu uses public methods such as add_student() to work with them.
Polymorphism	    The menu calls system.get_student_names(), and Python runs the method on the actual object. The program has one implementation, 
                    and the comments show how a database-backed subclass could respond to the same call.


I verified the edits were comments only and reran student entry, class lookups, and CSV export.
"""

import csv
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path


# One Student object groups the four fields for a single student.
# frozen=True makes those fields read-only after the object is created.
@dataclass(frozen=True)
class Student:
    """One student record. Store the phone as text to preserve leading zeros."""

    name: str
    class_name: str
    phone: str
    address: str

    def __post_init__(self) -> None:
        required_fields = (self.name, self.class_name, self.phone, self.address)
        if not all(value.strip() for value in required_fields):
            raise ValueError("Name, class, phone, and address are required.")


# 1. Abstraction. The base class describes the operations the menu can rely on.
# Each @abstractmethod declares what an operation does. A concrete class
# supplies the steps and must implement all four methods before it can be used.
class StudentManagementBase(ABC):
    """Define the operations every student management system must provide."""

    @abstractmethod
    def add_student(self, student: Student) -> None:
        """Store one student record."""

    @abstractmethod
    def get_student_names(self, class_name: str) -> list[str]:
        """Return the names of students in the given class."""

    @abstractmethod
    def get_student_contacts(self, class_name: str) -> list[tuple[str, str]]:
        """Return (name, phone) pairs for the given class."""

    @abstractmethod
    def export_data(self, class_name: str) -> Path:
        """Export the given class to CSV and return the file path."""


# 2. Inheritance. StudentManagementSystem is a child of StudentManagementBase.
# It follows the parent's blueprint by providing the four required methods.
class StudentManagementSystem(StudentManagementBase):
    """Store students in memory and provide class-based operations."""

    def __init__(self) -> None:
        # 3. Encapsulation. Keep the student list inside this object. Python
        # name-mangles __students to discourage accidental outside access.
        # The menu uses public methods such as add_student() to work with it.
        self.__students: list[Student] = []

    def add_student(self, student: Student) -> None:
        self.__students.append(student)

    def get_student_names(self, class_name: str) -> list[str]:
        # Return a fresh list of names so edits to the result cannot affect
        # the stored student records.
        return [student.name for student in self._students_in_class(class_name)]

    def get_student_contacts(self, class_name: str) -> list[tuple[str, str]]:
        return [
            (student.name, student.phone)
            for student in self._students_in_class(class_name)
        ]

    def export_data(self, class_name: str) -> Path:
        students = self._students_in_class(class_name)
        if not students:
            raise ValueError(f"No students found in class {class_name!r}.")

        # Replace characters that are unsuitable in a filename, such as '/'.
        class_label = students[0].class_name.strip()
        safe_label = re.sub(r"[^\w-]+", "_", class_label).strip("_") or "class"
        file_stem = f"students_{safe_label[:48]}"
        directory = Path.cwd()
        path = directory / f"{file_stem}.csv"
        copy_number = 2

        # The 'x' mode creates a new file and protects earlier exports.
        while True:
            try:
                csv_file = path.open("x", encoding="utf-8", newline="")
            except FileExistsError:
                path = directory / f"{file_stem}_{copy_number}.csv"
                copy_number += 1
            else:
                break

        with csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["name", "class", "phone", "address"])
            for student in students:
                writer.writerow([
                    student.name, student.class_name, student.phone, student.address
                ])

        return path

    def _students_in_class(self, class_name: str) -> list[Student]:
        # The single underscore marks this shared filtering helper as internal.
        class_key = class_name.strip().casefold()
        return [
            student for student in self.__students
            if student.class_name.strip().casefold() == class_key
        ]


def main() -> None:
    # 4. Polymorphism through method overriding. A call such as
    # system.get_student_names(class_name) runs the method on the actual object.
    # This program provides one implementation. A database-backed subclass
    # could implement the same method, and the menu would use the same call.
    system = StudentManagementSystem()
    menu = """
Student Management System
1. Add student
2. Show student names by class
3. Show student names and phone numbers by class
4. Export a class to CSV
X. Exit
"""

    while True:
        print(menu)
        try:
            choice = input("Choose an option: ").strip().lower()

            if choice == "x":
                print("Goodbye!")
                return

            if choice == "1":
                student = Student(
                    name=input("Student name: ").strip(),
                    class_name=input("Class or standard (e.g. Class-A or 10A): ").strip(),
                    phone=input("Phone number: ").strip(),
                    address=input("Address: ").strip(),
                )
                system.add_student(student)
                print(f"Added {student.name} to {student.class_name}.")
            elif choice == "2":
                class_name = input("Class or standard: ")
                names = system.get_student_names(class_name)
                if not names:
                    print("No students found for that class.")
                for name in names:
                    print(name)
            elif choice == "3":
                class_name = input("Class or standard: ")
                contacts = system.get_student_contacts(class_name)
                if not contacts:
                    print("No students found for that class.")
                for name, phone in contacts:
                    print(f"{name} | {phone}")
            elif choice == "4":
                class_name = input("Class or standard: ")
                path = system.export_data(class_name)
                print(f"Exported to {path}")
            else:
                print("Enter 1, 2, 3, 4, or X.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return


if __name__ == "__main__":
    main()
