from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Sum, Count, Avg
from django.utils import timezone
from datetime import datetime, timedelta
from calendar import month_name
from commissions.models import EmployeeUser, SaleReport, Car
from apps.accounts.views import mfa_required

@login_required
@mfa_required
def dashboard(request):
    user = request.user
    
    # Get user's sale reports
    if user.is_manager:
        # Managers see all data
        user_reports = SaleReport.objects.all()
        all_employees = EmployeeUser.objects.filter(is_active=True)
    else:
        # Regular employees see only their data
        user_reports = SaleReport.objects.filter(employee=user)
        all_employees = None
    
    # Calculate key metrics
    approved_reports = user_reports.filter(status='approved')
    pending_reports = user_reports.filter(status='pending')
    
    total_earnings = approved_reports.aggregate(Sum('payout'))['payout__sum'] or 0
    total_approved_sales = approved_reports.count()
    pending_count = pending_reports.count()
    
    # This month calculations
    current_month = timezone.now().month
    current_year = timezone.now().year
    this_month_approved = approved_reports.filter(
        date_sold__month=current_month,
        date_sold__year=current_year
    )
    this_month_sales_count = this_month_approved.count()
    this_month_earnings = this_month_approved.aggregate(Sum('payout'))['payout__sum'] or 0
    
    # Recent submissions (last 5)
    recent_reports = user_reports.order_by('-date_sold')[:5]
    
    # Additional metrics for visualization
    avg_sale_value = approved_reports.aggregate(Avg('sale_price'))['sale_price__avg'] or 0
    avg_payout = approved_reports.aggregate(Avg('payout'))['payout__avg'] or 0
    
    # Car inventory status (for managers)
    car_stats = {}
    if user.is_manager:
        total_cars = Car.objects.count()
        available_cars = Car.objects.filter(status='available').count()
        sold_cars = Car.objects.filter(status='sold').count()
        pending_cars = Car.objects.filter(status='pending').count()
        
        car_stats = {
            'total': total_cars,
            'available': available_cars,
            'sold': sold_cars,
            'pending': pending_cars,
        }
    
    context = {
        'user': user,
        'total_earnings': total_earnings,
        'total_approved_sales': total_approved_sales,
        'this_month_sales_count': this_month_sales_count,
        'this_month_earnings': this_month_earnings,
        'pending_count': pending_count,
        'recent_reports': recent_reports,
        'avg_sale_value': avg_sale_value,
        'avg_payout': avg_payout,
        'is_manager': user.is_manager,
        'car_stats': car_stats,
        'all_employees_count': all_employees.count() if all_employees else None,
    }
    
    return render(request, 'dashboard.html', context)

@login_required
def chart_data(request):
    """AJAX endpoint for chart data"""
    user = request.user
    chart_type = request.GET.get('type', 'earnings')  # 'earnings' or 'sales'
    
    # Generate data for last 6 months
    chart_data = generate_monthly_data(user, chart_type)
    
    return JsonResponse({
        'labels': chart_data['labels'],
        'datasets': [{
            'label': 'Commission Earnings' if chart_type == 'earnings' else 'Sales Count',
            'data': chart_data['data'],
            'borderColor': 'rgb(59, 130, 246)' if chart_type == 'earnings' else 'rgb(34, 197, 94)',
            'backgroundColor': 'rgba(59, 130, 246, 0.1)' if chart_type == 'earnings' else 'rgba(34, 197, 94, 0.1)',
            'tension': 0.4,
        }]
    })

def generate_monthly_data(user, chart_type='earnings'):
    """Generate chart data for the last 6 months"""
    labels = []
    data = []
    
    # Get current date
    today = timezone.now().date()
    
    # Determine which reports to use
    if user.is_manager:
        base_reports = SaleReport.objects.all()
    else:
        base_reports = SaleReport.objects.filter(employee=user)
    
    # Generate data for last 6 months
    for i in range(5, -1, -1):  # 5, 4, 3, 2, 1, 0 (last 6 months)
        # Calculate the month and year
        target_date = today.replace(day=1) - timedelta(days=i*30)
        month = target_date.month
        year = target_date.year
        
        # Get month name (short format)
        month_label = month_name[month][:3]  # Jan, Feb, etc.
        labels.append(month_label)
        
        # Get approved reports for this month
        monthly_reports = base_reports.filter(
            status='approved',
            date_sold__month=month,
            date_sold__year=year
        )
        
        if chart_type == 'earnings':
            # Sum of payouts for the month
            monthly_value = monthly_reports.aggregate(Sum('payout'))['payout__sum'] or 0
            data.append(float(monthly_value))
        else:  # sales count
            monthly_value = monthly_reports.count()
            data.append(monthly_value)
    
    return {
        'labels': labels,
        'data': data
    }
