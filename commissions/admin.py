from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from . import models


@admin.register(models.EmployeeUser)
class CustomUserAdmin(BaseUserAdmin):
    model = models.EmployeeUser
    list_display = ('username', 'email', 'employee_number', 'is_manager')
    fieldsets = BaseUserAdmin.fieldsets + (
        (None, {
            'fields': (
                'employee_number',
                'phone_number',
                'tax_county',
                'tax_state',
                'tax_withholding',
                'k401_contribution',
                'is_manager'
            )
        }),
    )


@admin.register(models.Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('vin', 'make', 'model', 'year', 'sale_price', 'status')
    list_filter = ('status',)
    search_fields = ('vin', 'make', 'model', 'stock_number')


@admin.register(models.SaleReport)
class SaleReportAdmin(admin.ModelAdmin):
    list_display = ('car', 'employee', 'date_sold', 'sale_price', 'payout', 'status')
    list_filter = ('status', 'employee')
    search_fields = ('car__stock_number', 'employee__username')
