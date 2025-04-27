# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

from users.models import CustomUser
from users.serializer import RegisterCustomUserSerializer
from utils.texts import static_texts
from .forms import LoginForm, SignUpForm


def login_view(request):
    form = LoginForm(request.POST or None)
    msg = None

    if request.method == "POST":

        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if isinstance(user, CustomUser):

                login(request, user)
                return redirect("/scan")
            else:
                msg = 'Invalid credentials'
        else:
            msg = 'Error validating the form'

    context = {
        'app_name': static_texts.proj_name,
        'app_desc': static_texts.proj_desc,
        'greeting': 'Hello there!',
        'important_message': 'This is a dynamic message from Python.',
        'button_label': 'Click Me',
        "form": form,
        "msg": msg
    }

    return render(request, "accounts/login.html", context)


def register_user(request):
    msg = None
    success = False

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():

            content = {
                "username": form.cleaned_data.get("username"),
                "password": form.cleaned_data.get("password1"),
                "email": form.cleaned_data.get("email"),
            }

            serializer = RegisterCustomUserSerializer(data=content)
            try:
                if serializer.is_valid():
                    try:
                        serializer.save()  # This returns the saved model instance
                        success = True
                        msg = 'User created - please <a href="/login">login</a>.'

                    except Exception as e:
                        msg = str(e)
                else:
                    msg = str(serializer.errors)
            except Exception as e:
                msg = str(serializer.errors)

            # msg = 'User created - please <a href="/login">login</a>.'
            # success = True

            return redirect("/login/")

        else:
            msg = 'Form is not valid'
    else:
        form = SignUpForm()

    context = {
        'app_name': static_texts.proj_name,
        'app_desc': static_texts.proj_desc,
        'greeting': 'Hello there!',
        'important_message': 'This is a dynamic message from Python.',
        'button_label': 'Click Me',
        "form": form,
        "msg": msg,
        "success": success
    }

    return render(request, "accounts/register.html", context)
