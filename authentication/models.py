from django.conf import settings
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    phone = models.CharField(max_length=30, blank=True)
    country = models.CharField(max_length=100, blank=True)
    interest_field = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username


class Certificate(models.Model):
    KIND_CHOICES = [
        ("IELTS", "IELTS"),
        ("TOEFL", "TOEFL"),
        ("SAT", "SAT"),
        ("ACT", "ACT"),
        ("GRE", "GRE"),
        ("GMAT", "GMAT"),
        ("DTM", "DTM"),
        ("MILLIY", "Milliy sertifikat"),
        ("OTHER", "Boshqa"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="certificates",
    )
    kind = models.CharField(max_length=20, choices=KIND_CHOICES)
    title = models.CharField(max_length=150, blank=True)
    score = models.CharField(max_length=50)
    issued_on = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} - {self.kind} {self.score}"
