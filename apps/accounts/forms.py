from django import forms
from django.contrib.auth.forms import UserCreationForm
from commissions.models import EmployeeUser  
from decimal import Decimal

class EmployeeUserCreationForm(UserCreationForm):
    # Override username field with custom validation
    username = forms.CharField(
        max_length=150,
        validators=[],  # Remove default validators
        help_text="Required. 150 characters or fewer. Letters and numbers only.",
        error_messages={
            'unique': "A user with that username already exists.",
        },
    )

    # Make employee_number read-only and auto-generated
    employee_number = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={'readonly': 'readonly', 'placeholder': 'Auto-generated'}),
        help_text="Employee number will be automatically assigned"
    )
    
    # Make tax_withholding calculated automatically
    tax_withholding = forms.DecimalField(
        max_digits=5,
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={'readonly': 'readonly', 'step': '0.01'}),
        help_text="Calculated as County Tax + State Tax"
    )

    class Meta:
        model = EmployeeUser
        fields = ('username',
                  'first_name', 
                  'last_name',                    
                  'email', 
                  'employee_number', 
                  'tax_county', 
                  'tax_state', 
                  'tax_withholding', 
                  'k401_contribution', 
                  'phone_number'
        )

    def clean_username(self):
        """Simple username validation - letters and numbers only"""
        username = self.cleaned_data['username']
        
        if not username.isalnum():
            raise forms.ValidationError("Username must contain only letters and numbers.")
        
        if EmployeeUser.objects.filter(username=username).exists():
            raise forms.ValidationError("Username already taken.")
            
        return username
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Generate employee number for display
        if not self.instance.pk:
            next_emp_num = self.get_next_employee_number()
            self.fields['employee_number'].initial = next_emp_num

    def get_next_employee_number(self):
        """Generate next employee number"""
        # Get the highest existing employee number
        last_employee = EmployeeUser.objects.filter(
            employee_number__startswith='EMP'
        ).order_by('employee_number').last()
        
        if last_employee and last_employee.employee_number.startswith('EMP'):
            # Extract number part and increment
            try:
                last_num = int(last_employee.employee_number[3:])
                next_num = last_num + 1
            except ValueError:
                next_num = 1
        else:
            next_num = 1
        
        return f"EMP{next_num:03d}"
    
    def save(self, commit=True):
        """Override save to set calculated fields before saving"""
        user = super().save(commit=False)
        
        # Calculate tax_withholding as sum of county and state
        tax_county = self.cleaned_data.get('tax_county', 0) or 0
        tax_state = self.cleaned_data.get('tax_state', 0) or 0
        
        try:
            county_rate = Decimal(str(tax_county))
            state_rate = Decimal(str(tax_state))
            user.tax_withholding = county_rate + state_rate
        except (ValueError, TypeError):
            user.tax_withholding = Decimal('0.00')
        
        # Set employee number if not set
        if not user.employee_number:
            user.employee_number = self.get_next_employee_number()
        
        if commit:
            user.save()
        return user
 

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
