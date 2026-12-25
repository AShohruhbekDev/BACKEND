from django.db import models


class University(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    ownership = models.CharField(max_length=100, blank=True)
    founded_year = models.PositiveSmallIntegerField(null=True, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to="universities/", blank=True, null=True)

    international_grant = models.BooleanField(default=False)
    grant_details = models.TextField(blank=True)

    avg_sat = models.CharField(max_length=100, blank=True)
    avg_gpa = models.CharField(max_length=100, blank=True)
    ielts_requirement = models.CharField(max_length=100, blank=True)
    acceptance_rate = models.CharField(max_length=100, blank=True)
    annual_intake = models.CharField(max_length=100, blank=True)
    tuition = models.CharField(max_length=150, blank=True)

    programs = models.CharField(max_length=300, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Field(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Ranking(models.Model):
    field = models.ForeignKey(Field, on_delete=models.CASCADE, related_name="rankings")
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name="rankings")
    rank = models.PositiveSmallIntegerField()

    class Meta:
        ordering = ["rank"]
        unique_together = ("field", "university")

    def __str__(self):
        return f"{self.field} #{self.rank}: {self.university}"
