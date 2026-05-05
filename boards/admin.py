from django.contrib import admin
from .models import Board, TaskList, Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 0

class TaskListInline(admin.TabularInline):
    model = TaskList
    extra = 0

@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "created_at")
    search_fields = ("title", "description")
    filter_horizontal = ("members",)
    inlines = [TaskListInline]

@admin.register(TaskList)
class TaskListAdmin(admin.ModelAdmin):
    list_display = ("title", "board", "position")
    list_filter = ("board",)
    inlines = [TaskInline]

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "task_list", "assigned_to", "priority", "due_date", "is_completed")
    list_filter = ("priority", "is_completed", "due_date")
    search_fields = ("title", "description", "labels")
