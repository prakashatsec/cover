from django.shortcuts import render, redirect


def bookcover(request):
    return render(request, "bookcover/book.html")


def old_static_bookcover_url(request):
    return redirect("/")

