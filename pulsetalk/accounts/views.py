from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import get_user_model

User = get_user_model()

# ---------------- Register View ----------------
def register_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return render(request, 'accounts/register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return render(request, 'accounts/register.html')

        user = User.objects.create_user(
            email=email,
            password=password,
            username=username
        )

        messages.success(request, "Registration successful! You can now login.")
        return redirect('login')

    return render(request, 'accounts/register.html')


# ---------------- Login View ----------------
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)

        if user:
            login(request, user)
            return redirect('/chat/')  # Redirect to chat page
        else:
            messages.error(request, "Invalid email or password.")

    return render(request, 'accounts/login.html')
