from django.shortcuts import render
from django.contrib.auth import get_user_model
from django.utils.crypto import get_random_string
from django.core.mail import send_mail
from .models import Invite

User = get_user_model()

def create_invite(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if not email:
            return render(request, 'create_invite.html', {'error': 'Email is required'})

        # Create the invite
        invite = Invite.objects.create(email=email, invited_by=request.user)

        # Full signup link
        link = request.build_absolute_uri(f"/accounts/signup/?invite={invite.token}")

        # Send the invite email
        send_mail(
            subject="You're invited to join AutoDealer Pro",
            message=f"You've been invited to join AutoDealer Pro.\n\nCreate your account here:\n{link}",
            from_email="no-reply@autodealerpro.online",
            recipient_list=[email],
            fail_silently=False
        )

        return render(request, 'create_invite.html', {
            'invite_link': link,
            'success': True
        })

    return render(request, 'create_invite.html')
