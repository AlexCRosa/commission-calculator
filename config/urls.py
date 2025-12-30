from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from commissions import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Accounts app URLs
    path('accounts/', include('apps.accounts.urls')),
    path('', lambda request: redirect('login')),

    # Dashboard app URLs
    path('', include('apps.dashboard.urls')),

    path('reports/', views.reports, name='reports'), 

    # Commission app URLs
    path('calculator/', views.commission_calculator, name='commission_calculator'),
    path('api/calculate-commission/', views.calculate_commission_api, name='calculate_commission_api'),
    path('api/get-car-details/', views.get_car_details, name='get_car_details'),
    path('api/submit-sale/', views.submit_sale, name='submit_sale'),

    # Manager Approval Denial URL
    path('commission-evaluation/', views.commission_evaluation, name='commission_evaluation'),
    path('api/manager-approval-denial/', views.manager_approval_denial, name='manager_approval_denial'),
    path('api/report-details/<int:report_id>/', views.get_report_details, name='get_report_details'),

    # Notifications
    path('notifications/', include('notifications.urls')),

    # ✅ Invites (NEW)
    path('invites/', include('invites.urls')),
]
