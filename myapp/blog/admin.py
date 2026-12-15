from django.contrib import admin

#register your models here
from .models import Post,AboutUs

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'content')
    search_fields = ('title', 'content')

admin.site.register(Post,PostAdmin)
admin.site.register(AboutUs)

# Register your models here.
