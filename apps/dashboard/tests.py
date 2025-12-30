# apps/dashboard/tests.py
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.utils import timezone
from decimal import Decimal
from datetime import date
import json

from commissions.models import Car, SaleReport

User = get_user_model()


class DashboardViewTests(TestCase):
    def setUp(self):
        """Set up test data for each test"""
        self.client = Client()
        
        # Create test users
        self.manager = User.objects.create_user(
            username='testmanager',
            email='manager@test.com',
            password='testpass123',
            first_name='Test',
            last_name='Manager',
            employee_number='MGR999',
            phone_number='555-0199',
            tax_county='Test County',
            tax_state='NC',
            tax_withholding=Decimal('20.00'),
            is_manager=True
        )
        
        self.salesperson1 = User.objects.create_user(
            username='testsales1',
            email='sales1@test.com',
            password='testpass123',
            first_name='Test',
            last_name='Salesperson1',
            employee_number='EMP998',
            phone_number='555-0198',
            tax_county='Test County',
            tax_state='NC',
            tax_withholding=Decimal('18.00'),
            is_manager=False
        )
        
        self.salesperson2 = User.objects.create_user(
            username='testsales2',
            email='sales2@test.com',
            password='testpass123',
            first_name='Test',
            last_name='Salesperson2',
            employee_number='EMP997',
            phone_number='555-0197',
            tax_county='Test County',
            tax_state='NC',
            tax_withholding=Decimal('18.00'),
            is_manager=False
        )
        
        # Create test cars
        self.car1 = Car.objects.create(
            vin='TEST123456789',
            make='Toyota',
            model='Camry',
            year=2023,
            color='Blue',
            trim='LE',
            condition='New',
            sale_price=Decimal('30000.00'),
            status='sold'
        )
        
        self.car2 = Car.objects.create(
            vin='TEST987654321',
            make='Honda',
            model='Civic',
            year=2023,
            color='Red',
            trim='LX',
            condition='New',
            sale_price=Decimal('25000.00'),
            status='sold'
        )
        
        self.car3 = Car.objects.create(
            vin='TEST555666777',
            make='Ford',
            model='F-150',
            year=2023,
            color='White',
            trim='XLT',
            condition='New',
            sale_price=Decimal('45000.00'),
            status='available'
        )
        
        # Create test sales - current year and month for testing
        current_year = timezone.now().year
        current_month = timezone.now().month
        
        self.sale1 = SaleReport.objects.create(
            date_sold=date(current_year, current_month, 15),
            car=self.car1,
            employee=self.salesperson1,
            sale_price=Decimal('30000.00'),
            withholding=Decimal('1500.00'),
            payout=Decimal('3000.00'),
            approved=True
        )
        
        self.sale2 = SaleReport.objects.create(
            date_sold=date(current_year, current_month, 20),
            car=self.car2,
            employee=self.salesperson2,
            sale_price=Decimal('25000.00'),
            withholding=Decimal('1250.00'),
            payout=Decimal('2500.00'),
            approved=True
        )
        
        # Pending sale for testing
        self.sale3 = SaleReport.objects.create(
            date_sold=date(current_year, current_month - 1 if current_month > 1 else 12, 10),
            car=self.car3,
            employee=self.salesperson1,
            sale_price=Decimal('45000.00'),
            withholding=Decimal('2250.00'),
            payout=Decimal('4500.00'),
            approved=False
        )

    def test_dashboard_requires_login(self):
        """Test that dashboard requires authentication"""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_manager_dashboard_view(self):
        """Test manager can access dashboard and sees all data"""
        self.client.login(username='testmanager', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome back, Test!')
        self.assertContains(response, 'Total Company Earnings')
        
        # Manager should see all sales data
        context = response.context
        self.assertTrue(context['is_manager'])
        self.assertEqual(context['total_approved_sales'], 2)  # 2 approved sales
        self.assertEqual(context['pending_count'], 1)  # 1 pending sale
        self.assertEqual(float(context['total_earnings']), 5500.00)  # 3000 + 2500

    def test_salesperson_dashboard_view(self):
        """Test salesperson can access dashboard and sees only their data"""
        self.client.login(username='testsales1', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome back, Test!')
        self.assertContains(response, 'Total Earnings')  # Not "Company" earnings
        
        # Salesperson should see only their sales data
        context = response.context
        self.assertFalse(context['is_manager'])
        self.assertEqual(context['total_approved_sales'], 1)  # Only 1 approved sale for this user
        self.assertEqual(context['pending_count'], 1)  # 1 pending sale for this user
        self.assertEqual(float(context['total_earnings']), 3000.00)  # Only their earnings

    def test_other_salesperson_dashboard_view(self):
        """Test second salesperson sees only their data"""
        self.client.login(username='testsales2', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        
        self.assertEqual(response.status_code, 200)
        
        context = response.context
        self.assertFalse(context['is_manager'])
        self.assertEqual(context['total_approved_sales'], 1)  # Only 1 approved sale
        self.assertEqual(context['pending_count'], 0)  # No pending sales for this user
        self.assertEqual(float(context['total_earnings']), 2500.00)  # Only their earnings

    def test_recent_reports_display(self):
        """Test that recent reports are displayed correctly"""
        self.client.login(username='testmanager', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        
        self.assertEqual(response.status_code, 200)
        context = response.context
        
        # Manager should see all recent reports
        recent_reports = context['recent_reports']
        self.assertEqual(len(recent_reports), 3)  # All 3 sales
        
        # Check that reports are ordered by date (newest first)
        dates = [report.date_sold for report in recent_reports]
        self.assertEqual(dates, sorted(dates, reverse=True))

    def test_dashboard_template_rendering(self):
        """Test that dashboard template renders correctly"""
        self.client.login(username='testmanager', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'dashboard.html')  # Updated to match your actual template path
        
        # Check for key elements in template
        self.assertContains(response, 'Commission Trends')
        self.assertContains(response, 'Sales Performance')
        self.assertContains(response, 'Recent Activity')
        self.assertContains(response, 'Status Overview')


class ChartDataAPITests(TestCase):
    def setUp(self):
        """Set up test data for chart API tests"""
        self.client = Client()
        
        # Create test user
        self.user = User.objects.create_user(
            username='chartuser',
            email='chart@test.com',
            password='testpass123',
            employee_number='CHART001',
            phone_number='555-0196',
            tax_county='Test County',
            tax_state='NC',
            tax_withholding=Decimal('18.00'),
            is_manager=False
        )
        
        # Create test car and sales for different months
        self.car = Car.objects.create(
            vin='CHART123456789',
            make='Test',
            model='Car',
            year=2023,
            color='Blue',
            trim='Base',
            condition='New',
            sale_price=Decimal('20000.00'),
            status='sold'
        )
        
        current_year = timezone.now().year
        
        # Create sales in different months for chart testing
        self.sale_current_month = SaleReport.objects.create(
            date_sold=date(current_year, timezone.now().month, 1),
            car=self.car,
            employee=self.user,
            sale_price=Decimal('20000.00'),
            withholding=Decimal('1000.00'),
            payout=Decimal('2000.00'),
            approved=True
        )

    def test_chart_data_requires_login(self):
        """Test that chart data API requires authentication"""
        response = self.client.get(reverse('chart_data'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_chart_data_earnings_response(self):
        """Test chart data API returns correct earnings data"""
        self.client.login(username='chartuser', password='testpass123')
        response = self.client.get(reverse('chart_data'), {'type': 'earnings'})
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        
        # Parse JSON response
        data = json.loads(response.content)
        
        # Check response structure
        self.assertIn('labels', data)
        self.assertIn('datasets', data)
        self.assertEqual(len(data['datasets']), 1)
        self.assertEqual(data['datasets'][0]['label'], 'Commission Earnings')

    def test_chart_data_sales_response(self):
        """Test chart data API returns correct sales count data"""
        self.client.login(username='chartuser', password='testpass123')
        response = self.client.get(reverse('chart_data'), {'type': 'sales'})
        
        self.assertEqual(response.status_code, 200)
        
        # Parse JSON response
        data = json.loads(response.content)
        
        # Check response structure
        self.assertIn('labels', data)
        self.assertIn('datasets', data)
        self.assertEqual(data['datasets'][0]['label'], 'Sales Count')

    def test_chart_data_default_type(self):
        """Test chart data API defaults to earnings when no type specified"""
        self.client.login(username='chartuser', password='testpass123')
        response = self.client.get(reverse('chart_data'))
        
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.content)
        self.assertEqual(data['datasets'][0]['label'], 'Commission Earnings')


class ModelIntegrationTests(TestCase):
    """Test that the dashboard correctly integrates with the models"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='modeltest',
            email='model@test.com',
            password='testpass123',
            employee_number='MODEL001',
            phone_number='555-0195',
            tax_county='Test County',
            tax_state='NC',
            tax_withholding=Decimal('18.00'),
            is_manager=False
        )
        
        self.car = Car.objects.create(
            vin='MODEL123456789',
            make='Model',
            model='Test',
            year=2023,
            color='Black',
            trim='Test',
            condition='New',
            sale_price=Decimal('35000.00'),
            status='sold'
        )

    def test_sale_report_creation_affects_dashboard(self):
        """Test that creating a new sale affects dashboard metrics"""
        # Login and get initial dashboard state
        self.client.login(username='modeltest', password='testpass123')
        response1 = self.client.get(reverse('dashboard'))
        initial_earnings = response1.context['total_earnings']
        initial_sales = response1.context['total_approved_sales']
        
        # Create a new approved sale
        SaleReport.objects.create(
            date_sold=date(2025, 9, 15),
            car=self.car,
            employee=self.user,
            sale_price=Decimal('35000.00'),
            withholding=Decimal('1750.00'),
            payout=Decimal('3500.00'),
            approved=True
        )
        
        # Get dashboard state after creating sale
        response2 = self.client.get(reverse('dashboard'))
        new_earnings = response2.context['total_earnings']
        new_sales = response2.context['total_approved_sales']
        
        # Verify the dashboard reflects the new sale
        self.assertEqual(new_sales, initial_sales + 1)
        self.assertEqual(float(new_earnings), float(initial_earnings) + 3500.00)

    def test_pending_vs_approved_sales_counting(self):
        """Test that pending and approved sales are counted correctly"""
        # Create approved sale
        SaleReport.objects.create(
            date_sold=date(2025, 9, 10),
            car=self.car,
            employee=self.user,
            sale_price=Decimal('35000.00'),
            withholding=Decimal('1750.00'),
            payout=Decimal('3500.00'),
            approved=True
        )
        
        # Create pending sale
        car2 = Car.objects.create(
            vin='PENDING123456789',
            make='Pending',
            model='Car',
            year=2023,
            color='White',
            trim='Test',
            condition='New',
            sale_price=Decimal('40000.00'),
            status='pending'
        )
        
        SaleReport.objects.create(
            date_sold=date(2025, 9, 20),
            car=car2,
            employee=self.user,
            sale_price=Decimal('40000.00'),
            withholding=Decimal('2000.00'),
            payout=Decimal('4000.00'),
            approved=False
        )
        
        self.client.login(username='modeltest', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        
        # Only approved sales should count toward earnings
        self.assertEqual(response.context['total_approved_sales'], 1)
        self.assertEqual(response.context['pending_count'], 1)
        self.assertEqual(float(response.context['total_earnings']), 3500.00)


class DashboardSecurityTests(TestCase):
    """Test security aspects of the dashboard"""
    
    def setUp(self):
        self.manager = User.objects.create_user(
            username='securitymanager',
            password='testpass123',
            employee_number='SECMGR001',
            phone_number='555-0194',
            tax_county='Test County',
            tax_state='NC',
            tax_withholding=Decimal('20.00'),
            is_manager=True
        )
        
        self.salesperson = User.objects.create_user(
            username='securitysales',
            password='testpass123',
            employee_number='SECSALES001',
            phone_number='555-0193',
            tax_county='Test County',
            tax_state='NC',
            tax_withholding=Decimal('18.00'),
            is_manager=False
        )

    def test_salesperson_cannot_see_other_employee_data(self):
        """Test that salespersons can only see their own data"""
        # This is already tested above, but worth having as explicit security test
        self.client.login(username='securitysales', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        
        # Verify that user object in context is the logged-in user
        self.assertEqual(response.context['user'], self.salesperson)

    def test_chart_data_respects_user_permissions(self):
        """Test that chart data API respects user permissions"""
        self.client.login(username='securitysales', password='testpass123')
        response = self.client.get(reverse('chart_data'))
        
        self.assertEqual(response.status_code, 200)
        # The API should only return data for the logged-in user
        # (specific data validation would depend on having test data)

    def test_unauthorized_access_redirects(self):
        """Test that unauthorized users are redirected to login"""
        # Test dashboard
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)
        
        # Test chart data API
        response = self.client.get(reverse('chart_data'))
        self.assertEqual(response.status_code, 302)