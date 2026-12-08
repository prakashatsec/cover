from django.contrib import admin
from django.urls import path
from bookcover import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.bookcover, name="home"),
    path("bookcover/", views.bookcover, name="bookcover"),
    path("static/bookcover", views.old_static_bookcover_url),
]
