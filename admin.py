from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'age',
        'email',
        'phone',
        'course',
        'created_date'
    )

    search_fields = ('name', 'email',)

    list_filter = ('course', 'created_at')

    @admin.display(description='Date')
    def created_date(self, obj):
        return obj.created_at.date()