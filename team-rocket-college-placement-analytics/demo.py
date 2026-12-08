"""
Small practice program for Member 2.
Run from the project root:
    python member2_demo.py
"""

from modules.data_structures import LinkedList, InterviewQueue


student1 = {
    "name": "Asha",
    "usn": "1DB25CS001",
    "department": "CSE",
    "cgpa": 8.5
}

student2 = {
    "name": "Rahul",
    "usn": "1DB25CS002",
    "department": "ISE",
    "cgpa": 7.8
}

student3 = {
    "name": "Meera",
    "usn": "1DB25CS003",
    "department": "ECE",
    "cgpa": 9.1
}


print("=== LINKED LIST ===")
student_list = LinkedList()
student_list.insert(student1)
student_list.insert(student2)
student_list.insert(student3)
student_list.display()
print("Total students:", student_list.count())

print("\n=== INTERVIEW QUEUE ===")
interview_queue = InterviewQueue()
interview_queue.enqueue(student1)
interview_queue.enqueue(student2)
interview_queue.enqueue(student3)

interview_queue.display()

print("\nCalling the first student for interview:")
called_student = interview_queue.dequeue()
print(called_student["name"], "-", called_student["usn"])

print("\nQueue after dequeue:")
interview_queue.display()

