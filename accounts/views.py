from django.shortcuts import render
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.http import JsonResponse

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken

from .mongo import profiles_collection


def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            refresh = RefreshToken.for_user(user)

            return JsonResponse({
                "status": "success",
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "username": user.username,
                "redirect_url": "/profile/"
            })

        return JsonResponse({
            "status": "error",
            "message": "Invalid username or password"
        })

    return render(
        request,
        "accounts/login.html"
    )


def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if not all([
            username,
            email,
            password1,
            password2
        ]):
            return JsonResponse({
                "status": "error",
                "message": "All fields are required"
            })

        if password1 != password2:
            return JsonResponse({
                "status": "error",
                "message": "Passwords do not match"
            })

        if User.objects.filter(username=username).exists():
            return JsonResponse({
                "status": "error",
                "message": "Username already exists"
            })

        if User.objects.filter(email=email).exists():
            return JsonResponse({
                "status": "error",
                "message": "Email already exists"
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        return JsonResponse({
            "status": "success",
            "redirect_url": "/"
        })

    return render(
        request,
        "accounts/register.html"
    )


def profile_page(request):

    return render(
        request,
        "accounts/profile.html"
    )


def profile_api(request):

    auth_header = request.headers.get("Authorization")

    if not auth_header:
        return JsonResponse({
            "status": "error",
            "message": "Token missing"
        }, status=401)

    try:

        token = auth_header.split(" ")[1]

        validated_token = JWTAuthentication().get_validated_token(
            token
        )

        user = JWTAuthentication().get_user(
            validated_token
        )

    except (InvalidToken, Exception):

        return JsonResponse({
            "status": "error",
            "message": "Invalid token"
        }, status=401)

    username = user.username

    existing_profile = profiles_collection.find_one(
        {"username": username}
    )

    if request.method == "POST":

        age = request.POST.get("age")
        dob = request.POST.get("dob")
        contact = request.POST.get("contact")
        address = request.POST.get("address")

        profiles_collection.update_one(
            {"username": username},
            {
                "$set": {
                    "username": username,
                    "age": age,
                    "dob": dob,
                    "contact": contact,
                    "address": address
                }
            },
            upsert=True
        )

        return JsonResponse({
            "status": "success",
            "message": "Profile updated successfully"
        })

    return JsonResponse({
        "status": "success",
        "username": username,
        "profile": existing_profile if existing_profile else {}
    })


def logout_view(request):

    return JsonResponse({
        "status": "success"
    })