from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings

from invites.models import Invite
from .forms import EmployeeUserCreationForm, LoginForm

from django.http import JsonResponse
from django.db.models import Q
import json

from commissions.models import EmployeeUser

# MFA Imports
import pyotp
import qrcode
import io
import base64


def login_page_view(request):
    form = LoginForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)  # Start session
                
                # Check if user has 2FA enabled
                if user.mfa_enabled and user.totp_secret:
                    # Redirect to MFA verification
                    return redirect('mfa_verify')
                else:
                    # Redirect to 2FA setup
                    return redirect('mfa_setup')
            else:
                messages.error(request, "Invalid username or password")
    return render(request, 'login.html', {'form': form})


@login_required
def mfa_setup(request):
    """2FA setup page"""
    user = request.user
    
    if request.method == 'POST':
        # User is submitting verification code
        token = request.POST.get('code', '').strip()
        
        # Get the secret from session (generated when page loads)
        secret = request.session.get('temp_totp_secret')
        
        if not secret:
            messages.error(request, "Setup session expired. Please try again.")
            return redirect('mfa_setup')
        
        # Verify the token
        totp = pyotp.TOTP(secret)
        if totp.verify(token):
            # Token is valid, save the secret to user
            user.totp_secret = secret
            user.mfa_enabled = True
            user.save()
            
            # Clear the session
            del request.session['temp_totp_secret']
            
            messages.success(request, "Two-factor authentication has been set up successfully!")
            return redirect('/dashboard/')
        else:
            messages.error(request, "Invalid code. Please try again.")
    
    # Generate QR code for setup
    if not request.session.get('temp_totp_secret'):
        # Generate new secret for this session
        secret = pyotp.random_base32()
        request.session['temp_totp_secret'] = secret
    else:
        secret = request.session['temp_totp_secret']
    
    # Create TOTP URL
    totp_url = pyotp.totp.TOTP(secret).provisioning_uri(
        name=user.email or user.username,
        issuer_name="AutoDealer Pro"
    )
    
    # Generate QR code
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(totp_url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()
    
    context = {
        'qr_code': qr_code_base64,
        'secret_key': secret,
        'user': user,
    }
    return render(request, 'mfa_setup.html', context)

@login_required
def mfa_verify(request):
    """2FA verification page"""
    user = request.user
    
    if not user.mfa_enabled or not user.totp_secret:
        # User doesn't have 2FA set up, redirect to setup
        return redirect('mfa_setup')
    
    if request.method == 'POST':
        token = request.POST.get('code', '').strip()
        
        # Verify the token
        totp = pyotp.TOTP(user.totp_secret)
        if totp.verify(token):
            # Token is valid, mark as verified in session
            request.session['mfa_verified'] = True
            return redirect('/dashboard/')
        else:
            messages.error(request, 'Invalid verification code. Please try again.')
            return render(request, 'mfa_verify.html')
    
    return render(request, 'mfa_verify.html')


def logout_view(request):
    logout(request)  # Ends the user session
    return redirect('/accounts/login/')  # Redirect to your landing page


def account_creation_view(request):
    """Account creation - REQUIRES valid invite token"""
    
    # STEP 1: Check for invite token - REQUIRED
    invite_token = request.GET.get('invite')
    
    if not invite_token:
        messages.error(request, "Account creation requires a valid invitation. Contact your manager.")
        return redirect('login')
    
    # STEP 2: Validate invite token
    try:
        invite = Invite.objects.get(token=invite_token, accepted=False)
    except Invite.DoesNotExist:
        messages.error(request, "Invalid or expired invitation link. Contact your manager.")
        return redirect('login')
    
    # STEP 3: Handle form submission
    if request.method == 'POST':
        form = EmployeeUserCreationForm(request.POST)
        if form.is_valid():
            # Create the user account
            user = form.save()
            
            # Mark invite as accepted
            invite.accepted = True
            invite.save()
            
            # Log them in automatically
            login(request, user)
            messages.success(request, "Account created successfully! Welcome to AutoDealer Pro.")
            return redirect('/accounts/login/')
        else:
            # Form has errors, will be displayed in template
            pass
    else:
        # Pre-fill email from invite
        initial_data = {'email': invite.email}
        form = EmployeeUserCreationForm(initial=initial_data)
    
    context = {
        'form': form,
        'invite_email': invite.email,
        'from_invite': True
    }
    return render(request, 'accountCreation.html', context)


# MFA Required Decorator
def mfa_required(view_func):
    """Decorator to require MFA verification"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        
        if request.user.mfa_enabled:
            if not request.session.get('mfa_verified'):
                return redirect('mfa_verify')
        
        return view_func(request, *args, **kwargs)
    return wrapper


# User Management Views (for managers)
@login_required
@mfa_required
def user_management(request):
    """User management view for managers"""
    user = request.user
    if not user.is_manager:
        return render(request, 'unauthorized.html', status=403)

    # Get filter parameters
    search_term = request.GET.get('search', '').strip()
    role_filter = request.GET.get('role', 'all')
    status_filter = request.GET.get('status', 'all')

    # Base queryset - exclude superusers from the list
    users = EmployeeUser.objects.filter(is_superuser=False).order_by('first_name', 'last_name')

    # Apply search filter
    if search_term:
        users = users.filter(
            Q(first_name__icontains=search_term) |
            Q(last_name__icontains=search_term) |
            Q(email__icontains=search_term) |
            Q(employee_number__icontains=search_term)
        )

    # Apply role filter
    if role_filter == 'salesperson':
        users = users.filter(is_manager=False)
    elif role_filter == 'manager':
        users = users.filter(is_manager=True)

    # Apply status filter
    if status_filter == 'active':
        users = users.filter(is_active=True)
    elif status_filter == 'inactive':
        users = users.filter(is_active=False)

    # Calculate statistics
    all_users = EmployeeUser.objects.filter(is_superuser=False)
    total_users = all_users.count()
    active_users = all_users.filter(is_active=True).count()
    salespeople_count = all_users.filter(is_manager=False).count()
    managers_count = all_users.filter(is_manager=True).count()

    context = {
        'users': users,
        'current_user': user,
        'search_term': search_term,
        'role_filter': role_filter,
        'status_filter': status_filter,
        'total_users': total_users,
        'active_users': active_users,
        'salespeople_count': salespeople_count,
        'managers_count': managers_count,
    }
    return render(request, 'userManagement.html', context)

@login_required
@mfa_required
def toggle_user_status(request):
    """Toggle user active/inactive status"""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)
    
    user = request.user
    if not user.is_manager:
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    try:
        data = json.loads(request.body)
        user_id = data.get('user_id')
        
        if not user_id:
            return JsonResponse({
                'success': False,
                'error': 'User ID is required'
            }, status=400)
        
        # Get the user to toggle
        target_user = EmployeeUser.objects.get(id=user_id)
        
        # Prevent user from deactivating themselves
        if target_user.id == user.id:
            return JsonResponse({
                'success': False,
                'error': 'You cannot deactivate your own account'
            }, status=400)
        
        # Toggle the status
        target_user.is_active = not target_user.is_active
        target_user.save()
        
        return JsonResponse({
            'success': True,
            'message': f'User {"activated" if target_user.is_active else "deactivated"} successfully',
            'is_active': target_user.is_active
        })
        
    except EmployeeUser.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'User not found'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)

@login_required
@mfa_required
def update_user(request):
    """Update user information"""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)
    
    user = request.user
    if not user.is_manager:
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    try:
        data = json.loads(request.body)
        user_id = data.get('user_id')
        
        if not user_id:
            return JsonResponse({
                'success': False,
                'error': 'User ID is required'
            }, status=400)
        
        # Get the user to update
        target_user = EmployeeUser.objects.get(id=user_id)
        
        # Update fields if provided
        if 'first_name' in data:
            target_user.first_name = data['first_name'].strip()
        if 'last_name' in data:
            target_user.last_name = data['last_name'].strip()
        if 'email' in data:
            email = data['email'].strip()
            # Check for duplicate email (excluding current user)
            if EmployeeUser.objects.filter(email=email).exclude(id=target_user.id).exists():
                return JsonResponse({
                    'success': False,
                    'error': 'Email address already exists'
                }, status=400)
            target_user.email = email
        if 'employee_number' in data:
            emp_num = data['employee_number'].strip()
            # Check for duplicate employee number (excluding current user)
            if EmployeeUser.objects.filter(employee_number=emp_num).exclude(id=target_user.id).exists():
                return JsonResponse({
                    'success': False,
                    'error': 'Employee number already exists'
                }, status=400)
            target_user.employee_number = emp_num
        if 'is_manager' in data:
            target_user.is_manager = data['is_manager']
        
        target_user.save()
        
        return JsonResponse({
            'success': True,
            'message': 'User updated successfully'
        })
        
    except EmployeeUser.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'User not found'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)
    
@login_required
@mfa_required
def reset_user_mfa(request):
    """Reset MFA for a user (managers only)"""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)
    
    user = request.user
    if not user.is_manager:
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    try:
        data = json.loads(request.body)
        user_id = data.get('user_id')
        
        if not user_id:
            return JsonResponse({
                'success': False,
                'error': 'User ID is required'
            }, status=400)
        
        # Get the user whose MFA to reset
        target_user = EmployeeUser.objects.get(id=user_id)
        
        # Reset MFA
        target_user.mfa_enabled = False
        target_user.totp_secret = None
        target_user.save()
        
        return JsonResponse({
            'success': True,
            'message': f'MFA reset for {target_user.get_full_name()}. They will need to set up MFA on their next login.'
        })
        
    except EmployeeUser.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'User not found'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)

@login_required
@mfa_required
def delete_user(request):
    """Delete a user (only salespeople can be deleted)"""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)
    
    user = request.user
    if not user.is_manager:
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    try:
        data = json.loads(request.body)
        user_id = data.get('user_id')
        
        if not user_id:
            return JsonResponse({
                'success': False,
                'error': 'User ID is required'
            }, status=400)
        
        # Get the user to delete
        target_user = EmployeeUser.objects.get(id=user_id)
        
        # Prevent user from deleting themselves
        if target_user.id == user.id:
            return JsonResponse({
                'success': False,
                'error': 'You cannot delete your own account'
            }, status=400)
        
        # Only allow deletion of salespeople
        if target_user.is_manager:
            return JsonResponse({
                'success': False,
                'error': 'Cannot delete manager accounts. Change role to salesperson first.'
            }, status=400)
        
        user_name = f"{target_user.first_name} {target_user.last_name}"
        target_user.delete()
        
        return JsonResponse({
            'success': True,
            'message': f'User {user_name} deleted successfully'
        })
        
    except EmployeeUser.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'User not found'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)
