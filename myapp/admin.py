from django.contrib import admin
from .models import Review

admin.site.register(Review)

from .models import Post

admin.site.register(Post)
