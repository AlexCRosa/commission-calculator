import random
import json

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Q
from django.utils import timezone
from django.http import JsonResponse

from django.core.mail import send_mail   # <-- EMAIL SUPPORT

from notifications.models import Notification
from commissions.models import SaleReport, Car
from commissions.utils import calculate_commission

from apps.accounts.views import mfa_required


# -----------------------------------------------------------
# Commission Calculator
# -----------------------------------------------------------
@login_required
@mfa_required
def commission_calculator(request):
    user = request.user
    context = {
        'user': user,
        'is_manager': user.is_manager,
    }
    return render(request, 'commissionsCalculator.html', context)


# -----------------------------------------------------------
# Commission Calculation API
# -----------------------------------------------------------
@login_required
def calculate_commission_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)

    try:
        data = json.loads(request.body)
        stock_number = data.get('stock_number', '').strip()
        sale_date = data.get('sale_date', '')

        if not stock_number or not sale_date:
            return JsonResponse({
                'success': False,
                'error': 'Stock number and sale date are required'
            })

        try:
            car = Car.objects.get(stock_number__iexact=stock_number)
        except Car.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Vehicle not found'}, status=404)

        commission_data = calculate_commission(car, request.user)

        return JsonResponse({
            'success': True,
            'data': {
                'car_year': car.year,
                'car_make': car.make,
                'car_model': car.model,
                'sale_price': commission_data['sale_price'],
                'cost_price': commission_data['cost_price'],
                'gross_commission': int(commission_data['gross_commission']),
                'tax_deductions': int(commission_data['tax_deduction']),
                'k401_deductions': int(commission_data['k401_deduction']),
                'estimated_take_home': int(commission_data['net_commission']),
                'tax_rate': commission_data['tax_rate'],
                'k401_rate': commission_data['k401_rate'],
                'commission_rate': int(commission_data['commission_rate'])
            }
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


# -----------------------------------------------------------
# Get Car Details
# -----------------------------------------------------------
@login_required
def get_car_details(request):
    stock_number = request.GET.get('vin', '').strip()
    if not stock_number:
        return JsonResponse({'error': 'Stock number is required'}, status=400)

    try:
        car = Car.objects.get(stock_number__iexact=stock_number)

        return JsonResponse({
            'success': True,
            'data': {
                'year': car.year,
                'make': car.make,
                'model': car.model,
                'stock_number': car.stock_number,
                'sale_price': float(car.sale_price),
                'cost_price': float(car.cost_price),
            }
        })
    except Car.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Vehicle not found'})
    except:
        return JsonResponse({'success': False, 'error': 'An error occurred while fetching vehicle details'})


# -----------------------------------------------------------
# Manager Evaluation Page
# -----------------------------------------------------------
@login_required
def commission_evaluation(request):
    user = request.user
    if not user.is_manager:
        return render(request, 'unauthorized.html', status=403)

    status_filter = request.GET.get('status', 'pending')
    search_term = request.GET.get('search', '').strip()

    reports = SaleReport.objects.select_related('car', 'employee').all()

    if status_filter == 'pending':
        reports = reports.filter(status='pending')
    elif status_filter == 'approved':
        reports = reports.filter(status='approved')
    elif status_filter == 'denied':
        reports = reports.filter(status='denied')

    if search_term:
        reports = reports.filter(
            Q(car__stock_number__icontains=search_term) |
            Q(car__vin__icontains=search_term) |
            Q(employee__first_name__icontains=search_term) |
            Q(employee__last_name__icontains=search_term) |
            Q(employee__email__icontains=search_term)
        )

    reports = reports.order_by('-date_sold', '-id')

    all_reports = SaleReport.objects.all()
    today = timezone.now()
    start_of_month = today.replace(day=1, hour=0, minute=0, second=0)

    pending_count = all_reports.filter(status='pending').count()
    pending_value = all_reports.filter(status='pending').aggregate(Sum('payout'))['payout__sum'] or 0

    approved_count = all_reports.filter(status='approved', date_sold__gte=start_of_month).count()
    approved_value = all_reports.filter(status='approved', date_sold__gte=start_of_month).aggregate(Sum('payout'))['payout__sum'] or 0

    denied_count = all_reports.filter(status='denied', date_sold__gte=start_of_month).count()
    denied_value = all_reports.filter(status='denied', date_sold__gte=start_of_month).aggregate(Sum('payout'))['payout__sum'] or 0

    total_value = all_reports.filter(status='approved').aggregate(Sum('payout'))['payout__sum'] or 0

    return render(request, 'commissionEvaluation.html', {
        'reports': reports,
        'is_manager': user.is_manager,
        'user': user,
        'status_filter': status_filter,
        'search_term': search_term,
        'pending_count': pending_count,
        'pending_value': pending_value,
        'approved_count': approved_count,
        'approved_value': approved_value,
        'denied_count': denied_count,
        'denied_value': denied_value,
        'total_value': total_value,
    })


# -----------------------------------------------------------
# Submit Sale
# -----------------------------------------------------------
@login_required
@mfa_required
def submit_sale(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'})

    try:
        data = json.loads(request.body)
        stock_number = data.get('stock_number', '').strip()
        sale_date = data.get('sale_date', '')

        if not stock_number or not sale_date:
            return JsonResponse({'success': False, 'error': 'Stock number and sale date are required'})

        try:
            car = Car.objects.get(stock_number__iexact=stock_number)
        except Car.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Vehicle not found'})

        existing_sale = SaleReport.objects.filter(car=car, status__in=['pending', 'approved']).first()
        if existing_sale:
            return JsonResponse({
                'success': False,
                'error': f'Sale already exists for this vehicle (Status: {existing_sale.status})'
            })

        commission_data = calculate_commission(car, request.user)

        sale_report = SaleReport.objects.create(
            date_sold=sale_date,
            car=car,
            employee=request.user,
            sale_price=car.sale_price,
            withholding=commission_data['total_deductions'],
            payout=commission_data['net_commission'],
            status='pending'
        )

        car.status = 'pending'
        car.save(update_fields=['status'])

        return JsonResponse({'success': True, 'message': 'Sale submitted!'})

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})


# -----------------------------------------------------------
# APPROVE / DENY (WITH EMAIL + NOTIFICATION)
# -----------------------------------------------------------
@login_required
def manager_approval_denial(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'})

    user = request.user
    if not user.is_manager:
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    try:
        data = json.loads(request.body)
        report_ids = data.get('report_ids', [])
        action = data.get('action', '').lower()
        notes = data.get('notes', '')

        if action == 'denied':
            action = 'deny'

        if not report_ids or action not in ['approve', 'deny']:
            return JsonResponse({'success': False, 'error': 'Invalid action'})

        reports = SaleReport.objects.filter(id__in=report_ids).select_related('car', 'employee')

        if not reports.exists():
            return JsonResponse({'success': False, 'error': 'Reports not found'})

        # APPROVE
        if action == 'approve':
            for report in reports:
                report.status = 'approved'
                report.manager_note = notes
                report.save(update_fields=['status', 'manager_note'])

                report.car.status = 'sold'
                report.car.save(update_fields=['status'])

                Notification.objects.create(
                    user=report.employee,
                    title="Sale Approved",
                    body=f"Your sale for {report.car.make} {report.car.model} has been approved."
                )

                send_mail(
                    subject="Sale Approved",
                    message=f"Your sale for {report.car.make} {report.car.model} has been approved.\n\nManager Note: {notes}",
                    from_email="no-reply@autodealerpro.online",
                    recipient_list=[report.employee.email],
                    fail_silently=True
                )

            return JsonResponse({'success': True, 'message': 'Approved!'})

        # DENY
        else:
            for report in reports:
                report.status = 'denied'
                report.manager_note = notes
                report.save(update_fields=['status', 'manager_note'])

                report.car.status = 'available'
                report.car.save(update_fields=['status'])

                Notification.objects.create(
                    user=report.employee,
                    title="Sale Denied",
                    body=f"Your sale for {report.car.make} {report.car.model} was denied."
                )

                send_mail(
                    subject="Sale Denied",
                    message=f"Your sale for {report.car.make} {report.car.model} was denied.\n\nManager Note: {notes}",
                    from_email="no-reply@autodealerpro.online",
                    recipient_list=[report.employee.email],
                    fail_silently=True
                )

            return JsonResponse({'success': True, 'message': 'Denied!'})

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})


# -----------------------------------------------------------
# Get Report Details
# -----------------------------------------------------------
@login_required
def get_report_details(request, report_id):
    user = request.user
    if not user.is_manager:
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    try:
        report = SaleReport.objects.select_related('car', 'employee').get(id=report_id)

        commission_data = calculate_commission(report.car, report.employee)

        return JsonResponse({
            'success': True,
            'data': {
                'id': report.id,
                'employee_name': f"{report.employee.first_name} {report.employee.last_name}",
                'employee_email': report.employee.email,
                'employee_number': report.employee.employee_number,
                'stock_number': report.car.stock_number,
                'vin': report.car.vin,
                'car_year': report.car.year,
                'car_make': report.car.make,
                'car_model': report.car.model,
                'car_color': report.car.color,
                'car_trim': report.car.trim,
                'date_sold': report.date_sold.strftime('%Y-%m-%d'),
                'withholding': float(report.withholding),
                'payout': float(report.payout),
                'status': report.status,
                'manager_note': report.manager_note,
                'cost_price': commission_data['cost_price'],
                'sale_price': commission_data['sale_price'],
                'gross_profit': commission_data['gross_profit'],
                'gross_commission': commission_data['gross_commission'],
                'tax_rate': commission_data['tax_rate'],
                'tax_deduction': commission_data['tax_deduction'],
                'k401_rate': commission_data['k401_rate'],
                'k401_deduction': commission_data['k401_deduction'],
                'net_commission': commission_data['net_commission'],
            }
        })

    except SaleReport.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Not found'})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})


# -----------------------------------------------------------
# User Reports Page
# -----------------------------------------------------------
@login_required
def reports(request):
    user_sales = SaleReport.objects.filter(employee=request.user).select_related('car')
    return render(request, 'reports.html', {
        'user_sales': user_sales
    })
