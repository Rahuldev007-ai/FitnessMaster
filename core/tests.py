from django.contrib.auth.hashers import identify_hasher
from django.test import TestCase
from django.urls import reverse

from .admin import AdminForm
from .models import Admin


class HomeViewTests(TestCase):
    def test_home_page_renders(self):
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'FitnessMaster')


class AdminModelTests(TestCase):
    def test_password_is_hashed_on_save(self):
        admin_user = Admin.objects.create(
            username='fitness_admin',
            password='SuperSecretPassword123!',
            email='admin@fitnessmaster.local',
        )
        self.assertNotEqual(admin_user.password, 'SuperSecretPassword123!')
        self.assertIsNotNone(identify_hasher(admin_user.password))
        self.assertTrue(admin_user.check_password('SuperSecretPassword123!'))
        self.assertFalse(admin_user.check_password('WrongPassword'))

    def test_resave_does_not_rehash_password(self):
        admin_user = Admin.objects.create(
            username='fitness_admin',
            password='SuperSecretPassword123!',
            email='admin@fitnessmaster.local',
        )
        original_hash = admin_user.password
        admin_user.email = 'updated@fitnessmaster.local'
        admin_user.save()
        self.assertEqual(admin_user.password, original_hash)
        self.assertTrue(admin_user.check_password('SuperSecretPassword123!'))

    def test_admin_form_requires_password_on_create_and_preserves_on_edit(self):
        invalid_form = AdminForm(data={
            'username': 'newadmin',
            'password': '',
            'email': 'new@fitnessmaster.local',
        })
        self.assertFalse(invalid_form.is_valid())

        admin_user = Admin.objects.create(
            username='existing',
            password='InitialPassword123!',
            email='existing@fitnessmaster.local',
        )
        original_hash = admin_user.password
        edit_form = AdminForm(
            data={
                'username': 'existing',
                'password': '',
                'email': 'existing2@fitnessmaster.local',
            },
            instance=admin_user,
        )
        self.assertTrue(edit_form.is_valid(), edit_form.errors)
        updated = edit_form.save()
        self.assertEqual(updated.password, original_hash)
