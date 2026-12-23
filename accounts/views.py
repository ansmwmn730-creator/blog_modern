# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ProfileForm
from django.contrib.auth import update_session_auth_hash
from django.views.decorators.http import require_POST

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created successfully!")
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'accounts/register.html', {'form': form})
    
def user_login(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, "Welcome back!")
            return redirect('home')
        else:
            error = "Invalid username or password."

    return render(request, 'accounts/login.html', {
        'error': error
    })
    
@require_POST
def demo_login(request):
    from django.contrib.auth.models import User

    try:
        user = User.objects.get(username='demo_user')

        if not user.is_active or user.is_staff or user.is_superuser:
            messages.error(request, "Demo account is unavailable.")
            return redirect('login')

        login(request, user)
        messages.success(request, "Welcome! You are using the demo account.")

        return redirect('home')

    except User.DoesNotExist:
        messages.error(request, "Demo account is not available yet.")
        return redirect('login')
    
def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('home')


@login_required
def profile(request):
    return render(request, 'accounts/profile.html')
    
@login_required
def edit_profile(request):
    form = ProfileForm(
        request.POST or None,
        instance=request.user
    )

    if form.is_valid():
        form.save()
        messages.success(request, "Your profile has been updated successfully!")
        return redirect('profile')

    return render(request, 'blog/edit_profile.html', {
        'form': form
    })
    
@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Your password has been changed successfully!")
            return redirect('profile')
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'blog/change_password.html', {
        'form': form
    })