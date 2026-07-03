import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.db import connection
from courses.models import Course


def n_plus_one():
    print("\n=== N+1 PROBLEM ===")

    connection.queries.clear()

    courses = Course.objects.all()

    for c in courses:
        print(c.title)
        print(c.instructor.username)   # QUERY BERULANG
        print(c.category.name)         # QUERY BERULANG

    print("\nTotal queries (N+1):", len(connection.queries))


def optimized_query():
    print("\n=== OPTIMIZED QUERY ===")

    connection.queries.clear()

    courses = Course.objects.select_related(
        'instructor',
        'category'
    ).prefetch_related('lessons')

    for c in courses:
        print(c.title)
        print(c.instructor.username)
        print(c.category.name)

    print("\nTotal queries (optimized):", len(connection.queries))


n_plus_one()
optimized_query()