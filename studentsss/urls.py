from django.urls import path
from . import views

app_name = 'studentsss'

urlpatterns = [
    path("about/", views.about, name='about'),
    path("contact/", views.contact, name='contact'),
    path("example/", views.example, name='example'),
    path("index/", views.index, name='index'),
    path("students/", views.student_list, name='student_list'),
    path("student/create/", views.StudentCreateView.as_view(), name='student_create'),
    path("student/update/<int:student_id>", views.StudentUpdateView.as_view(), name='student_update'),
    path("student_detail/<int:student_id>/", views.student_detail, name='student_detail'),

    path("my_model/list", views.MyModelListView.as_view(), name='my_model_list'),
    path("my_model/create", views.MyModelCreateView.as_view(), name='my_model_create'),
    path("my_model/detail/<int:pk>", views.MyModelDetailView.as_view(), name='my_model_detail'),
    path("my_model/update/<int:pk>", views.MyModelUpdateView.as_view(), name='my_model_update'),
    path("my_model/delete/<int:pk>", views.MyModelDeleteView.as_view(), name='my_model_delete'),
]
