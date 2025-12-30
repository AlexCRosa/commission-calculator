from django.test import TestCase
from django.urls import reverse

# Create your tests here.
class LoginPageTest(TestCase):
    def test_login_page_status_code(self):
        response = self.client.get('/accounts/login/')
        self.assertEqual(response.status_code, 200)

    
    def test_login_page_template(self):
        response = self.client.get('/accounts/login/')
        self.assertTemplateUsed(response, 'login.html')


    def test_url_available_by_name(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)


class AccountCreationPageTest(TestCase):
    def test_account_creation_page_status_code(self):
        response = self.client.get('/accounts/signup/')
        self.assertEqual(response.status_code, 200)


    def test_account_creation_page_template(self):
        response = self.client.get('/accounts/signup/')
        self.assertTemplateUsed(response, 'accountCreation.html')


    def test_url_available_by_name(self):
        response = self.client.get(reverse('create-account'))
        self.assertEqual(response.status_code, 200)


class EmployeeLoginPageTest(TestCase):
    def test_employee_login_page_status_code(self):
        response = self.client.get('/accounts/employee-login/')
        self.assertEqual(response.status_code, 200)

    
    def test_employee_login_page_template(self):
        response = self.client.get('/accounts/employee-login/')
        self.assertTemplateUsed(response, 'employeeLogin.html')


    def test_url_available_by_name(self):
        response = self.client.get(reverse('employee-login'))
        self.assertEqual(response.status_code, 200)


    def test_employee_login_buttons(self):
        response = self.client.get('/accounts/employee-login/')
        self.assertContains(response, "window.location.href='/accounts/signup'")
        self.assertContains(response, "window.location.href='/accounts/login'")
