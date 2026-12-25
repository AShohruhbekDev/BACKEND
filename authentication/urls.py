from django.urls import path

from .views import (
    CertificateDeleteView,
    CertificateListCreateView,
    LoginView,
    LogoutView,
    ProfileView,
    RegisterView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("certificates/", CertificateListCreateView.as_view(), name="certificates"),
    path("certificates/<int:pk>/", CertificateDeleteView.as_view(), name="certificate-delete"),
]
