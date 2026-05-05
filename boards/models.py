from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Board(models.Model):
    title = models.CharField("Título", max_length=120)
    description = models.TextField("Descripción", blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="owned_boards", verbose_name="Propietario")
    members = models.ManyToManyField(User, blank=True, related_name="member_boards", verbose_name="Miembros")
    created_at = models.DateTimeField("Fecha de creación", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Tablero"
        verbose_name_plural = "Tableros"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("board_detail", kwargs={"pk": self.pk})


class TaskList(models.Model):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name="lists", verbose_name="Tablero")
    title = models.CharField("Título", max_length=120)
    position = models.PositiveIntegerField("Posición", default=0)

    class Meta:
        ordering = ["position", "id"]
        verbose_name = "Lista de tareas"
        verbose_name_plural = "Listas de tareas"

    def __str__(self):
        return f"{self.board.title} - {self.title}"


class Task(models.Model):
    PRIORITY_LOW = "baja"
    PRIORITY_MEDIUM = "media"
    PRIORITY_HIGH = "alta"

    PRIORITY_CHOICES = [
        (PRIORITY_LOW, "Baja"),
        (PRIORITY_MEDIUM, "Media"),
        (PRIORITY_HIGH, "Alta"),
    ]

    task_list = models.ForeignKey(TaskList, on_delete=models.CASCADE, related_name="tasks", verbose_name="Lista")
    title = models.CharField("Título", max_length=160)
    description = models.TextField("Descripción", blank=True)
    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_tasks",
        verbose_name="Asignada a",
    )
    priority = models.CharField("Prioridad", max_length=10, choices=PRIORITY_CHOICES, default=PRIORITY_MEDIUM)
    labels = models.CharField("Etiquetas", max_length=160, blank=True, help_text="Separar etiquetas por comas")
    due_date = models.DateField("Fecha límite", null=True, blank=True)
    is_completed = models.BooleanField("Completada", default=False)
    created_at = models.DateTimeField("Fecha de creación", auto_now_add=True)
    updated_at = models.DateTimeField("Última actualización", auto_now=True)

    class Meta:
        ordering = ["due_date", "-priority", "-created_at"]
        verbose_name = "Tarea"
        verbose_name_plural = "Tareas"

    def __str__(self):
        return self.title
