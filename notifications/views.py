from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Notification

@login_required
def list_notifications(request):
    notes = Notification.objects.filter(user=request.user).order_by('-created_at')[:50]
    data = [
        {
            'id': n.id,
            'title': n.title,
            'body': n.body,
            'created_at': n.created_at.strftime('%Y-%m-%d %H:%M'),
            'read': n.read
        } for n in notes
    ]
    return JsonResponse({'notifications': data})

@login_required
def mark_as_read(request, note_id):
    try:
        note = Notification.objects.get(id=note_id, user=request.user)
        note.read = True
        note.save(update_fields=['read'])
        return JsonResponse({'success': True})
    except Notification.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Not found'}, status=404)
