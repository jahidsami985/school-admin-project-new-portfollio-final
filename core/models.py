from django.contrib.auth.models import AbstractUser
from django.db import models


# Custom User with roles
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, blank=True)

    class Meta:
        app_label = 'core'

    # Override groups and user_permissions with related_name to avoid conflict
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_users',
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_users',
        blank=True
    )

    def __str__(self):
        return f"{self.username} ({self.role})"


# Student Profile
class Student(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    roll = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=50)
    phone = models.CharField(max_length=15, blank=True)
    # ⚠️ Removed duplicate email — already in CustomUser
    # Use user.email instead

    def __str__(self):
        return f"{self.user.username} - {self.roll}"


# Teacher Profile
class Teacher(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True)
    # ⚠️ Removed duplicate name + email — already in CustomUser
    # Use user.get_full_name() and user.email instead

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.subject})"


# Courses
class Course(models.Model):
    title = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    credit = models.PositiveIntegerField()
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.title} ({self.code})"


# Enrollment (Many-to-Many between Student & Course with extra fields)
class Enrollment(models.Model):
    STATUS_CHOICES = (
        ('enrolled', 'Enrolled'),
        ('completed', 'Completed'),
        ('dropped', 'Dropped'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    grade = models.CharField(max_length=2, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='enrolled')

    class Meta:
        unique_together = ('student', 'course')  # ✅ Prevent duplicate enrollments

    def __str__(self):
        return f"{self.student.user.username} → {self.course.title} ({self.status})"
