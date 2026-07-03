from courses.models import Course
from django.db import connection

print("=== WITHOUT OPTIMIZATION ===")
Course.objects.all()
print(len(connection.queries))

connection.queries.clear()

print("=== WITH OPTIMIZATION ===")
Course.objects.for_listing()
print(len(connection.queries))