from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from apps.accounts.models import User
from apps.courses.models import Course, Category


class CourseAPITestCase(APITestCase):
    def setUp(self):
        # Users
        self.instructor = User.objects.create_user(
            username="instructor",
            email="instructor@gmail.com",
            password="pass123",
            role="instructor",
        )
        self.student = User.objects.create_user(
            username="student",
            email="student@test.com",
            password="pass123",
            role="student",
        )

        # Category
        self.category = Category.objects.create(name="Programming", slug="programming")

        # Course
        self.course = Course.objects.create(
            title="Python Basics",
            description="Intro to Python",
            category=self.category,
            level="beginner",
            created_by=self.instructor,
        )

    def test_list_courses(self):
        url = reverse("course-list")  # from DefaultRouter
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["results"][0]["title"], "Python Basics")

    def test_instructor_can_create_course(self):
        self.client.force_authenticate(user=self.instructor)
        url = reverse("course-list")
        payload = {
            "title": "Django Advanced",
            "description": "Deep dive into Django",
            "category_id": self.category.id,
            "level": "advanced",
        }
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Course.objects.filter(title="Django Advanced").exists())

    def test_student_cannot_create_course(self):
        self.client.force_authenticate(user=self.student)
        url = reverse("course-list")
        payload = {
            "title": "Java Basics",
            "description": "Intro to Java",
            "category_id": self.category.id,
            "level": "beginner",
        }
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_instructor_can_update_own_course(self):
        self.client.force_authenticate(user=self.instructor)
        url = reverse("course-detail", args=[self.course.id])
        response = self.client.patch(url, {"title": "Python for Beginners"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.course.refresh_from_db()
        self.assertEqual(self.course.title, "Python for Beginners")

    def test_other_instructor_cannot_update_course(self):
        other_instructor = User.objects.create_user(
            username="other",
            email="other@test.com",
            password="pass123",
            role="instructor",
        )
        self.client.force_authenticate(user=other_instructor)
        url = reverse("course-detail", args=[self.course.id])
        response = self.client.patch(url, {"title": "Hack attempt"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
