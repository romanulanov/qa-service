import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from questions.models import Question, Answer


@pytest.mark.django_db
def test_create_question():
    client = APIClient()
    url = reverse("questions")
    payload = {"text": "Какой лучший язык программирования?"}
    response = client.post(url, payload, format="json")

    assert response.status_code == 201
    assert Question.objects.count() == 1
    assert Question.objects.first().text == payload["text"]


@pytest.mark.django_db
def test_create_blank_question():
    client = APIClient()
    url = reverse("questions")
    payload = {"text": ""}
    response = client.post(url, payload, format="json")

    assert response.status_code == 400
    assert "text" in response.data


@pytest.mark.django_db
def test_create_blank_answer():
    client = APIClient()
    question = Question.objects.create(text="Тестовый ответ")
    url = reverse("question-answers", kwargs={"pk": question.id})
    payload = {"text": ""}
    response = client.post(url, payload, format="json")

    assert response.status_code == 400
    assert "text" in response.data


@pytest.mark.django_db
def test_create__answer_without_question():
    client = APIClient()
    invalid_question_id = 999
    url = reverse("question-answers", kwargs={"pk": invalid_question_id})
    payload = {"text": "Тестовый ответ"}
    response = client.post(url, payload, format="json")

    assert response.status_code == 404


@pytest.mark.django_db
def test_get_questions():
    Question.objects.create(text="2+2?")
    Question.objects.create(text="3+6?")
    client = APIClient()
    url = reverse("questions")
    response = client.get(url)

    assert response.status_code == 200
    assert len(response.data) == 2
    assert response.data[0]["text"] == "3+6?"


@pytest.mark.django_db
def test_get_question_detail():
    question = Question.objects.create(text="3+3?")
    client = APIClient()
    url = reverse("question", kwargs={"pk": question.id})
    response = client.get(url)

    assert response.status_code == 200
    assert response.data["text"] == "3+3?"


@pytest.mark.django_db
def test_delete_question():
    question = Question.objects.create(text="8+8?")
    client = APIClient()
    url = reverse("question", kwargs={"pk": question.id})
    response = client.delete(url)

    assert response.status_code == 204
    assert Question.objects.count() == 0


@pytest.mark.django_db
def test_create_answer_to_question():
    question = Question.objects.create(text="5+3?")
    client = APIClient()
    url = reverse("question-answers", kwargs={"pk": question.id})
    payload = {"text": "8"}
    response = client.post(url, payload, format="json")

    assert response.status_code == 201
    assert Answer.objects.count() == 1
    assert Answer.objects.first().text == "8"


@pytest.mark.django_db
def test_list_answers_for_question():
    question = Question.objects.create(text="2*2?")
    Answer.objects.create(text="4", question=question)
    Answer.objects.create(text="5", question=question)
    client = APIClient()
    url = reverse("question-answers", kwargs={"pk": question.id})
    response = client.get(url)

    assert response.status_code == 200
    assert len(response.data) == 2
    assert response.data[0]["text"] == "5"


@pytest.mark.django_db
def test_delete_answer():
    question = Question.objects.create(text="2*2?")
    answer = Answer.objects.create(text="4", question=question)
    client = APIClient()
    url = reverse("answer", kwargs={"pk": answer.id})
    response = client.delete(url)

    assert response.status_code == 204
    assert Answer.objects.count() == 0
