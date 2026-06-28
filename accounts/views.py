from django.shortcuts import render
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.core.cache import cache
import uuid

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

            session_id = str(uuid.uuid4())

            cache.set(
                session_id,
                user.username,
                timeout=3600
            )

            return JsonResponse({
                "status": "success",
                "session_id": session_id,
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

    session_id = request.headers.get("SessionID")

    if not session_id:

        return JsonResponse({
            "status": "error",
            "message": "Session missing"
        }, status=401)

    username = cache.get(session_id)

    if not username:

        return JsonResponse({
            "status": "error",
            "message": "Invalid session"
        }, status=401)

    existing_profile = profiles_collection.find_one(
        {"username": username}
    )
    if existing_profile:
        existing_profile.pop("_id", None)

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


def check_session(request):

    session_id = request.headers.get("SessionID")

    if not session_id:
        return JsonResponse({
            "valid": False
        })

    username = cache.get(session_id)

    if username:
        return JsonResponse({
            "valid": True,
            "username": username
        })

    return JsonResponse({
        "valid": False
    })


def logout_view(request):

    session_id = request.headers.get("SessionID")

    if session_id:
        cache.delete(session_id)

    return JsonResponse({
        "status": "success"
    })