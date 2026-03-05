from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    # example: /polls/
    path("", views.index, name="index"),
    # example: /polls/42/
    path("<int:question_id>/", views.detail, name="detail"),
    # example: /polls/42/results/
    path("<int:question_id>/results/", views.results, name="results"),
    # example: /polls/42/vote/
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
