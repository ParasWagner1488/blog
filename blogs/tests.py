from django.test import TestCase
from django.contrib.auth.models import User
from .models import *


class AccessTests(TestCase):
    def setUp(self):
        self.me = User.objects.create_user('anna')
        self.other = User.objects.create_user('ivan')

    def test_registration(self):
        password = 'Test-only!9087Q'
        self.client.post('/users/register/', dict(username='lera',password1=password,password2=password))
        self.assertIn('_auth_user_id', self.client.session)

    def test_logout(self):
        self.client.force_login(self.me)
        self.assertEqual(self.client.get('/users/logout/').status_code,405)
        self.assertIn('_auth_user_id', self.client.session)
        self.client.post('/users/logout/')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_guest(self):
        self.assertEqual(self.client.get('/posts/new/').status_code,302)

    def test_missing(self):
        self.client.force_login(self.me)
        self.assertEqual(self.client.get('/posts/999/edit/').status_code,404)

    def test_create_and_edit(self):
        self.client.force_login(self.me)
        data = dict(title='Alpha',text="News",owner=self.other.pk)
        self.client.post('/posts/new/',data)
        obj = BlogPost.objects.get()
        self.assertEqual(obj.owner,self.me)
        url = f'/posts/{obj.pk}/edit/'
        self.assertEqual(self.client.get(url).status_code,200)
        data.update(title='Beta')
        self.client.post(url,data)
        obj.refresh_from_db()
        self.assertEqual(obj.title,'Beta')
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(url,data).status_code,404)

    def test_empty(self):
        self.assertContains(self.client.get('/'),'Публикаций пока нет')

    def test_public_order(self):
        for title in ['First','Second']:
            BlogPost.objects.create(owner=self.me,title=title,text='Read me')
        response = self.client.get('/')
        self.assertContains(response,'Read me',count=2)
        self.assertEqual([p.title for p in response.context['posts']],['Second','First'])
        self.assertNotContains(response,'/edit/')
