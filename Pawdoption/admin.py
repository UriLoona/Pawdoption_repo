from django.contrib import admin
from .models import animal_posts, shelter, animal, acc_log

admin.site.register(animal_posts)
admin.site.register(shelter)
admin.site.register(animal)
admin.site.register(acc_log)

