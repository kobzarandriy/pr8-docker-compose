from django.contrib import admin
from django.urls import include, path
from django.shortcuts import redirect

urlpatterns = [
    path("", lambda r: redirect("/polls/")),
    path("polls/", include("polls_app.urls")),
    path("admin/", admin.site.urls),
]
