from django.urls import path
from .views import QuestionsView, QuestionDetailView,  QuestionAnswersView, AnswerDetailView


urlpatterns = [
    path("questions/", QuestionsView.as_view(), name="questions"),
    path("questions/<int:pk>/", QuestionDetailView.as_view(), name="question"),
    path("questions/<int:pk>/answers/",  QuestionAnswersView.as_view(), name="question-answers"),
    path("answers/<int:pk>/", AnswerDetailView.as_view(), name="answer"),
]
