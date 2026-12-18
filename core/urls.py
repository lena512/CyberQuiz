from django.urls import path
from . import views


urlpatterns = [
    path("", views.index, name="index"),

    path("course/", views.course, name="course"),
    path(
        "finance-course/",
        views.course,
        {"course_code": "financial"},
        name="finance_course",
    ),

    path("course/test/", views.test_view, name="test"),
    path(
        "finance-course/test/",
        views.test_view,
        {"course_code": "financial"},
        name="finance_test",
    ),

    path("course/result/", views.results, name="result_legacy"),

    path("course/result/<int:pk>/", views.result, name="result"),

    path("results/", views.results, name="results"),

    path("events/", views.events, name="events"),

    path("access-denied/", views.access_denied, name="access_denied"),
]
