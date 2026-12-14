from faker import Faker
from typing import Any

fake = Faker()


def generate_student(student_id: int) -> dict[str, Any]:
    student = {
        "ID": student_id,
        "სახელი": fake.first_name(),
        "გვარი": fake.last_name(),
        "ასაკი": fake.random_int(min=18, max=80)
    }

    return student


def generate_students(count: int) -> list[dict[str, Any]]:
    students = []

    for i in range(1, count + 1):
        student = generate_student(i)
        students.append(student)

    return students


print(generate_students(5))