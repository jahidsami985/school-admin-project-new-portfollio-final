
print("VIEWS.PY LOADED")


from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import SignUpForm, SignInForm

# Home Page
def home(request):
    return render(request, 'home.html')

# Sign Up
def sign_up(request):
    print("signup view is called ")
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            if not getattr(user, 'role', None):
                user.role = "student"
            user.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})  # template name corrected

# Sign In
def sign_in(request):
    print("SIGN IN VIEW CALLED")
    form = SignInForm()
    return render(request, 'signin.html', {'form': form})
# Logout
def log_out(request):
    logout(request)
    return redirect('home')
