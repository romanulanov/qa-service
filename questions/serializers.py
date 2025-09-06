from rest_framework import serializers
from .models import Question, Answer


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ["id", "user_id", "text", "created_at"]

    def validate_text(self, value):
        if not value.strip():
            raise serializers.ValidationError("Текст ответа не может быть пустым")
        return value


class QuestionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ["id", "text", "created_at", "answers"]

    def validate_text(self, value):
        if not value.strip():
            raise serializers.ValidationError("Текст вопроса не может быть пустым")
        return value
