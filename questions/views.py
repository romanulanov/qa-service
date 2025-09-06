from rest_framework import generics
from rest_framework.exceptions import NotFound
from .models import Question, Answer
from .serializers import QuestionSerializer, AnswerSerializer


class QuestionsView(generics.ListCreateAPIView):
    queryset = Question.objects.all().order_by("-created_at")
    serializer_class = QuestionSerializer


class QuestionDetailView(generics.RetrieveDestroyAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer


class QuestionAnswersView(generics.ListCreateAPIView):
    serializer_class = AnswerSerializer

    def get_queryset(self):
        question_id = self.kwargs.get("pk")
        return Answer.objects.filter(question_id=question_id).order_by("-created_at")

    def perform_create(self, serializer):
        try:
            question = Question.objects.get(pk=self.kwargs["pk"])
        except Question.DoesNotExist:
            raise NotFound(detail="Вопрос не найден")
        serializer.save(question=question)


class AnswerDetailView(generics.RetrieveDestroyAPIView):
    queryset = Answer.objects.all()
    serializer_class = AnswerSerializer
