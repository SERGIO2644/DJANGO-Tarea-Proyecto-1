from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Board, TaskList, Task

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Correo electrónico")

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class BoardForm(forms.ModelForm):
    class Meta:
        model = Board
        fields = ["title", "description", "members"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "members": forms.SelectMultiple(attrs={"class": "select-multiple"}),
        }


class TaskListForm(forms.ModelForm):
    class Meta:
        model = TaskList
        fields = ["title", "position"]


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["task_list", "title", "description", "assigned_to", "priority", "labels", "due_date", "is_completed"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "due_date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        board = kwargs.pop("board", None)
        super().__init__(*args, **kwargs)

        if board:
            self.fields["task_list"].queryset = board.lists.all()
            allowed_users = User.objects.filter(id__in=list(board.members.values_list("id", flat=True)) + [board.owner.id]).distinct()
            self.fields["assigned_to"].queryset = allowed_users
