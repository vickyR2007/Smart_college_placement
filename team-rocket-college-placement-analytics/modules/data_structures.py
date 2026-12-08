
"""
Member 2 - Data Structures
Smart College Placement Analytics System

This module contains:
1. Node and LinkedList for storing student records.
2. InterviewQueue for managing students waiting for interviews.

Student records are stored as dictionaries, for example:
{
    "name": "Asha",
    "usn": "1DB25CS001",
    "department": "CSE",
    "cgpa": 8.5
}
"""


class Node:
    """A single node in the linked list."""

    def __init__(self, student):
        self.student = student
        self.next = None


class LinkedList:
    """A singly linked list of student records."""

    def __init__(self):
        self.head = None

    def insert(self, student):
        """Insert a student record at the end of the linked list."""
        new_node = Node(student)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node

    def traverse(self):
        """Return all student records in list order."""
        students = []
        current = self.head

        while current is not None:
            students.append(current.student)
            current = current.next

        return students

    def display(self):
        """Print the student records in the linked list."""
        if self.head is None:
            print("Linked list is empty.")
            return

        current = self.head
        while current is not None:
            student = current.student
            print(
                f"Name: {student.get('name', 'N/A')}, "
                f"USN: {student.get('usn', 'N/A')}, "
                f"Department: {student.get('department', 'N/A')}, "
                f"CGPA: {student.get('cgpa', 'N/A')}"
            )
            current = current.next

    def is_empty(self):
        """Return True if the linked list has no nodes."""
        return self.head is None

    def count(self):
        """Return the number of student records."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total


class InterviewQueue:
    """A simple FIFO queue for students waiting for interviews."""

    def __init__(self):
        self.students = []

    def enqueue(self, student):
        """Add a student to the rear of the queue."""
        self.students.append(student)

    def dequeue(self):
        """Remove and return the student at the front of the queue."""
        if self.is_empty():
            print("Interview queue is empty.")
            return None

        return self.students.pop(0)

    def peek(self):
        """Return the student at the front without removing them."""
        if self.is_empty():
            return None

        return self.students[0]

    def display(self):
        """Print students in their interview order."""
        if self.is_empty():
            print("Interview queue is empty.")
            return

        print("Interview queue (front to rear):")
        for position, student in enumerate(self.students, start=1):
            print(
                f"{position}. {student.get('name', 'N/A')} "
                f"({student.get('usn', 'N/A')})"
            )

    def is_empty(self):
        """Return True if no students are waiting."""
        return len(self.students) == 0

    def size(self):
        """Return the number of students waiting."""
        return len(self.students)

