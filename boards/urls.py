from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path("tableros/nuevo/", views.board_create, name="board_create"),
    path("tableros/<int:pk>/", views.board_detail, name="board_detail"),
    path("tableros/<int:pk>/editar/", views.board_update, name="board_update"),
    path("tableros/<int:pk>/eliminar/", views.board_delete, name="board_delete"),

    path("tableros/<int:board_pk>/listas/nueva/", views.tasklist_create, name="tasklist_create"),
    path("listas/<int:pk>/editar/", views.tasklist_update, name="tasklist_update"),
    path("listas/<int:pk>/eliminar/", views.tasklist_delete, name="tasklist_delete"),

    path("tableros/<int:board_pk>/tareas/nueva/", views.task_create, name="task_create"),
    path("tareas/<int:pk>/editar/", views.task_update, name="task_update"),
    path("tareas/<int:pk>/eliminar/", views.task_delete, name="task_delete"),
    path("tareas/<int:pk>/mover/", views.task_move, name="task_move"),
    path("tareas/<int:pk>/completar/", views.task_toggle_complete, name="task_toggle_complete"),
]
