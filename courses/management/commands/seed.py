from django.core.management.base import BaseCommand
from users.models import User
from courses.models import Category, Course, Lesson


class Command(BaseCommand):
    def handle(self, *args, **kwargs):

        instructor = User.objects.create_user(
            username="instructor1",
            password="123",
            role="instructor"
        )

        student = User.objects.create_user(
            username="student1",
            password="123",
            role="student"
        )

        cat = Category.objects.create(name="Programming")

        course = Course.objects.create(
            title="Django Basics",
            description="Learn Django",
            instructor=instructor,
            category=cat
        )

        Lesson.objects.create(course=course, title="Intro", content="A", order=1)
        Lesson.objects.create(course=course, title="Models", content="B", order=2)

        self.stdout.write("SEED DATA CREATED")