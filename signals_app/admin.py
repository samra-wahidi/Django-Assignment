# Register your models here.
from django.contrib import admin
from .models import TestModel, LogModel

admin.site.register(TestModel)
admin.site.register(LogModel)