from django.db import models
from django.utils.timezone import now
import uuid


class Question(models.Model):
    text = models.TextField(verbose_name="Текст вопроса")
    created_at = models.DateTimeField(
        verbose_name="Время создания",
        default=now,
        editable=False,
        )

    class Meta:
        verbose_name = "Вопрос"
        verbose_name_plural = "Вопросы"

    def __str__(self):
        return self.text


class Answer(models.Model):
    question = models.ForeignKey(
        Question,
        verbose_name="Вопрос",
        related_name="answers",
        on_delete=models.CASCADE,
        )
    user_id = models.UUIDField(default=uuid.uuid4, editable=False)
    text = models.TextField(verbose_name="Текст ответа")
    created_at = models.DateTimeField(
        verbose_name="Время создания",
        default=now,
        editable=False,
        )

    class Meta:
        verbose_name = "Ответ"
        verbose_name_plural = "Ответы"

    def __str__(self):
        return self.text
