from django.db import models
from django.urls import reverse
from django.conf import settings


class shelter(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    contact_number = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name

class animal(models.Model):
    type = models.CharField(max_length=50)
    breed = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.type} — {self.breed}"

class animal_posts(models.Model):
    title = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="user_logs")
    animal = models.ManyToManyField(animal)
    shelter = models.ManyToManyField(shelter)
    description = models.TextField()
    manager = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL, null=True, blank=True,
    limit_choices_to={'is_manager':True}, related_name="managed_posts")
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse("animalpost_detail", kwargs={"pk": self.pk})

class acc_log(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="animal_posts")
    manager = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="manager_logs")
    action = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.manager:
            return f"{self.user.username} action: {self.action} (managed by {self.manager.username})"
        return f"{self.user.username} action: {self.action}"

