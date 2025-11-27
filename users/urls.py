from django.urls import path

from .views import (
    LoginView,
    ProfileView,
    RegisterView,
    UserCreateView,
    UserDeactivateView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("admin/users/create/", UserCreateView.as_view(), name="admin-user-create"),
    path(
        "admin/users/<int:pk>/deactivate/",
        UserDeactivateView.as_view(),
        name="admin-user-deactivate",
    ),
]
