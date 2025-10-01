from django.contrib import admin
from .models import Post

admin.site.register(Post)

from django.contrib import admin
from .models import Status, Post

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ("name", "description")

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("title", "content")