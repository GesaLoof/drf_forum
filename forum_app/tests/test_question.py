from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from forum_app.models import Question, Answer, Like
from django.contrib.auth.models import User
from forum_app.api.serializers import QuestionSerializer
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token


class LikeTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.question = Question.objects.create(
        title='Test Question',
        content='This is a test question.',
        author=self.user,
        category='backend'
        )
        self.like = Like.objects.create(user=self.user, question=self.question)

    def test_list_like(self):
        url = reverse('like-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)   

    def test_post_like(self):
        url = reverse('like-list')
        data = {
            'user': self.user.id,
            'question': self.question.id
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

class QuestionTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.question = Question.objects.create(
            title='Test Question',
            content='This is a test question.',
            author=self.user,
            category='backend'
        )
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

    def test_list_post_question(self):
        url = reverse('question-list')
        data = {
            'title': 'New Question',
            'content': 'This is a new question.',
            'author': self.user.id,
            'category': 'frontend'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_detail_question(self):
        url = reverse('question-detail', kwargs={'pk': self.question.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        expected_data = QuestionSerializer(self.question).data
        self.assertEqual(response.data, expected_data)


