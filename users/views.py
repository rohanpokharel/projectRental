from django.shortcuts import render, redirect
from .forms import UserRegisterForm, UserLoginForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.views.decorators.cache import never_cache

def main(request):
    return render(request, 'landingPage.html')

def landingPage(request):
    return redirect('main')

def register(request):
    if request.user.is_authenticated:
        return redirect('userdashboard')
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect("login")
        else:
            print(form.errors)

    else:
        form = UserRegisterForm()
    return render(request, "register.html", {'form': form})

@never_cache
def loginUser(request):
    if request.user.is_authenticated:
        return redirect('userdashboard')
    if request.method == "POST":
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('userdashboard') 
        else:
            print(form.errors)
            return render(request, 'login.html', {'form': form})
    else:
        form = UserLoginForm()
    return render(request, 'login.html', {'form' : form})

@never_cache
@login_required(login_url='login')
def userdashboard(request):
    user = request.user
    return render(request, 'userdashboard.html', {'user': user})

def userLogout(request):
    logout(request)
    messages.success(request, "Logged out successfullly.")
    return redirect('login')