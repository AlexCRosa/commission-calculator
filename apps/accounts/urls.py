from django.urls import path

from .views import (
    login_page_view, 
    account_creation_view, 
    logout_view,    

    user_management,
    toggle_user_status,
    update_user,
    delete_user,
    reset_user_mfa,

    mfa_setup,
    mfa_verify,
)

urlpatterns = [
    path('login/', login_page_view, name='login'),
    path('signup/', account_creation_view, name='create-account'),
    path('logout/', logout_view, name='logout'), 

    # MFA URLs
    path('mfa/setup/', mfa_setup, name='mfa_setup'),
    path('mfa/verify/', mfa_verify, name='mfa_verify'),

    # User Management URLs
    path('user-management/', user_management, name='user_management'),
    path('api/toggle-user-status/', toggle_user_status, name='toggle_user_status'),
    path('api/reset-user-mfa/', reset_user_mfa, name='reset_user_mfa'),
    path('api/update-user/', update_user, name='update_user'),
    path('api/delete-user/', delete_user, name='delete_user'),
]