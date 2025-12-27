from django.contrib import admin

from .models import Polls

class PollsAdmin(admin.ModelAdmin):
    list_display = ['brand','color','date','battery']
    list_filter = ['brand','color','date','battery']
    search_fields = ['brand','color','date','battery']

admin.site.register(Polls,PollsAdmin)


# Register your models here.
