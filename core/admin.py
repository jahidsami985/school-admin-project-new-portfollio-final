from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Student, Teacher, Course, Enrollment


# Custom User Admin
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'role')
    ordering = ('username',)


# Student Admin
class StudentAdmin(admin.ModelAdmin):
    list_display = ('user_username', 'user_email', 'roll', 'department', 'phone')
    search_fields = ('roll', 'department', 'user__username', 'user__email')

    def user_username(self, obj):
        return obj.user.username
    user_username.short_description = "Username"

    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = "Email"


# Teacher Admin
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('user_full_name', 'user_email', 'subject', 'phone')
    search_fields = ('user__first_name', 'user__last_name', 'subject', 'user__email')

    def user_full_name(self, obj):
        return obj.user.get_full_name() or obj.user.username
    user_full_name.short_description = "Name"

    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = "Email"


# Course Admin
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'code', 'credit', 'teacher')
    search_fields = ('title', 'code', 'teacher__user__username')


# Enrollment Admin
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'status', 'grade')
    list_filter = ('status', 'course')
    search_fields = ('student__user__username', 'course__title')


# Register models
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Student, StudentAdmin)
admin.site.register(Teacher, TeacherAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(Enrollment, EnrollmentAdmin)
