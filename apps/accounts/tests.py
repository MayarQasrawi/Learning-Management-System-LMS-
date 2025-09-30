# apps/accounts/tests.py
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import User

"""
To run the test:

python manage.py test apps.accounts
python manage.py test apps.accounts -v 2


"""
class AuthFlowTests(APITestCase):

    def setUp(self):
        # Create an admin user for admin tests
        self.admin_user = User.objects.create_superuser(
            username="adminuser",
            email="admin@example.com",
            password="AdminPass123",
            role="admin"
        )

    def test_student_registration_login_profile_flow(self):
        """
        Full flow:
        1. Register student
        2. Login
        3. Access /me
        4. Update profile
        5. Logout
        """
        # 1. Register
        register_url = reverse("register")
        student_data = {
            "username": "student1",
            "email": "student1@example.com",
            "password": "StrongPass123",
            "password_confirm": "StrongPass123",
        }
        response = self.client.post(register_url, student_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # 2. Login
        login_url = reverse("login")
        login_data = {"username": "student1", "password": "StrongPass123"}
        response = self.client.post(login_url, login_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        access_token = response.data["access"]
        refresh_token = response.data["refresh"]

        # Authenticate future requests
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")

        # 3. Access /me
        me_url = reverse("user-detail")
        response = self.client.get(me_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "student1")
        self.assertEqual(response.data["role"], "student")

        # 4. Update profile
        profile_url = reverse("profile")
        profile_data = {"bio": "Hello, I’m a student!", "phone": "123456789"}
        response = self.client.patch(profile_url, profile_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["bio"], "Hello, I’m a student!")

        # 5. Logout
        logout_url = reverse("logout")
        response = self.client.post(logout_url, {"refresh": refresh_token}, format="json")
        self.assertEqual(response.status_code, status.HTTP_205_RESET_CONTENT)

    def test_admin_can_create_instructor(self):
        """
        Test admin creating a new instructor user
        """
        # Login as admin
        login_url = reverse("login")
        response = self.client.post(login_url, {
            "username": "adminuser",
            "password": "AdminPass123"
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        access_token = response.data["access"]

        # Authenticate as admin
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")

        # Create instructor
        create_url = reverse("admin-create")
        instructor_data = {
            "username": "instructor1",
            "email": "instructor@example.com",
            "password": "InstructPass123",
            "password_confirm": "InstructPass123",
            "role": "instructor",
        }
        response = self.client.post(create_url, instructor_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="instructor1", role="instructor").exists())
