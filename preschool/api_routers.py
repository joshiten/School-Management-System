from django.urls import path,include

urlpatterns = [
    path('admapi/',include("app_modules.adminapp.api.urls")),
    path('parapi/',include("app_modules.parentapp.api.urls")),
]