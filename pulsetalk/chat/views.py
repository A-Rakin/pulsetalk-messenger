from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from .models import Message

User = get_user_model()

@login_required
def chat_view(request, receiver_id=None):
    users = User.objects.exclude(id=request.user.id)
    messages = []
    selected_user = None

    if receiver_id:
        selected_user = get_object_or_404(User, id=receiver_id)
        messages = Message.objects.filter(
            sender__in=[request.user, selected_user],
            receiver__in=[request.user, selected_user]
        ).order_by('timestamp')

    return render(request, 'chat/chat.html', {
        'users': users,
        'messages': messages,
        'selected_user': selected_user,
        'current_user': request.user
    })


@login_required
def send_message(request, receiver_id):
    if request.method == 'POST':
        receiver = get_object_or_404(User, id=receiver_id)
        content = request.POST.get('message')
        if content:
            Message.objects.create(sender=request.user, receiver=receiver, content=content)
    return redirect('chat', receiver_id=receiver_id)
