from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegisterForm, BoardForm, TaskListForm, TaskForm
from .models import Board, TaskList, Task

def home(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return render(request, "boards/home.html")


def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Cuenta creada correctamente.")
            return redirect("dashboard")
    else:
        form = RegisterForm()

    return render(request, "registration/register.html", {"form": form})


@login_required
def dashboard(request):
    boards = Board.objects.filter(Q(owner=request.user) | Q(members=request.user) | Q(lists__tasks__assigned_to=request.user)).distinct()
    assigned_tasks = Task.objects.filter(assigned_to=request.user).select_related("task_list", "task_list__board")[:8]
    return render(request, "boards/dashboard.html", {"boards": boards, "assigned_tasks": assigned_tasks})


def user_can_access_board(user, board):
    return board.owner == user or board.members.filter(id=user.id).exists() or board.lists.filter(tasks__assigned_to=user).exists()


@login_required
def board_detail(request, pk):
    board = get_object_or_404(Board, pk=pk)

    if not user_can_access_board(request.user, board):
        messages.error(request, "No tienes permiso para ver este tablero.")
        return redirect("dashboard")

    lists = board.lists.prefetch_related("tasks", "tasks__assigned_to")
    return render(request, "boards/board_detail.html", {"board": board, "lists": lists})


@login_required
def board_create(request):
    if request.method == "POST":
        form = BoardForm(request.POST)
        if form.is_valid():
            board = form.save(commit=False)
            board.owner = request.user
            board.save()
            form.save_m2m()

            TaskList.objects.create(board=board, title="Pendiente", position=1)
            TaskList.objects.create(board=board, title="En proceso", position=2)
            TaskList.objects.create(board=board, title="Hecho", position=3)

            messages.success(request, "Tablero creado correctamente.")
            return redirect("board_detail", pk=board.pk)
    else:
        form = BoardForm()

    return render(request, "boards/form.html", {"form": form, "title": "Crear tablero"})


@login_required
def board_update(request, pk):
    board = get_object_or_404(Board, pk=pk, owner=request.user)

    if request.method == "POST":
        form = BoardForm(request.POST, instance=board)
        if form.is_valid():
            form.save()
            messages.success(request, "Tablero actualizado correctamente.")
            return redirect("board_detail", pk=board.pk)
    else:
        form = BoardForm(instance=board)

    return render(request, "boards/form.html", {"form": form, "title": "Editar tablero"})


@login_required
def board_delete(request, pk):
    board = get_object_or_404(Board, pk=pk, owner=request.user)

    if request.method == "POST":
        board.delete()
        messages.success(request, "Tablero eliminado correctamente.")
        return redirect("dashboard")

    return render(request, "boards/confirm_delete.html", {"object": board, "title": "Eliminar tablero"})


@login_required
def tasklist_create(request, board_pk):
    board = get_object_or_404(Board, pk=board_pk, owner=request.user)

    if request.method == "POST":
        form = TaskListForm(request.POST)
        if form.is_valid():
            task_list = form.save(commit=False)
            task_list.board = board
            task_list.save()
            messages.success(request, "Columna creada correctamente.")
            return redirect("board_detail", pk=board.pk)
    else:
        form = TaskListForm()

    return render(request, "boards/form.html", {"form": form, "title": "Crear columna"})


@login_required
def tasklist_update(request, pk):
    task_list = get_object_or_404(TaskList, pk=pk, board__owner=request.user)

    if request.method == "POST":
        form = TaskListForm(request.POST, instance=task_list)
        if form.is_valid():
            form.save()
            messages.success(request, "Columna actualizada correctamente.")
            return redirect("board_detail", pk=task_list.board.pk)
    else:
        form = TaskListForm(instance=task_list)

    return render(request, "boards/form.html", {"form": form, "title": "Editar columna"})


@login_required
def tasklist_delete(request, pk):
    task_list = get_object_or_404(TaskList, pk=pk, board__owner=request.user)

    if request.method == "POST":
        board_pk = task_list.board.pk
        task_list.delete()
        messages.success(request, "Columna eliminada correctamente.")
        return redirect("board_detail", pk=board_pk)

    return render(request, "boards/confirm_delete.html", {"object": task_list, "title": "Eliminar columna"})


@login_required
def task_create(request, board_pk):
    board = get_object_or_404(Board, pk=board_pk)

    if not user_can_access_board(request.user, board):
        messages.error(request, "No tienes permiso para crear tareas en este tablero.")
        return redirect("dashboard")

    if request.method == "POST":
        form = TaskForm(request.POST, board=board)
        if form.is_valid():
            task = form.save()
            messages.success(request, "Tarea creada correctamente.")
            return redirect("board_detail", pk=task.task_list.board.pk)
    else:
        form = TaskForm(board=board)

    return render(request, "boards/form.html", {"form": form, "title": "Crear tarea"})


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    board = task.task_list.board

    if not user_can_access_board(request.user, board):
        messages.error(request, "No tienes permiso para editar esta tarea.")
        return redirect("dashboard")

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task, board=board)
        if form.is_valid():
            form.save()
            messages.success(request, "Tarea actualizada correctamente.")
            return redirect("board_detail", pk=board.pk)
    else:
        form = TaskForm(instance=task, board=board)

    return render(request, "boards/form.html", {"form": form, "title": "Editar tarea"})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    board = task.task_list.board

    if not user_can_access_board(request.user, board):
        messages.error(request, "No tienes permiso para eliminar esta tarea.")
        return redirect("dashboard")

    if request.method == "POST":
        task.delete()
        messages.success(request, "Tarea eliminada correctamente.")
        return redirect("board_detail", pk=board.pk)

    return render(request, "boards/confirm_delete.html", {"object": task, "title": "Eliminar tarea"})


@login_required
def task_move(request, pk):
    task = get_object_or_404(Task, pk=pk)
    board = task.task_list.board

    if not user_can_access_board(request.user, board):
        messages.error(request, "No tienes permiso para mover esta tarea.")
        return redirect("dashboard")

    if request.method == "POST":
        target_list_id = request.POST.get("task_list")
        target_list = get_object_or_404(TaskList, pk=target_list_id, board=board)
        task.task_list = target_list
        task.save()
        messages.success(request, "Tarea movida correctamente.")

    return redirect("board_detail", pk=board.pk)


@login_required
def task_toggle_complete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    board = task.task_list.board

    if not user_can_access_board(request.user, board):
        messages.error(request, "No tienes permiso para cambiar esta tarea.")
        return redirect("dashboard")

    task.is_completed = not task.is_completed
    task.save()
    return redirect("board_detail", pk=board.pk)
