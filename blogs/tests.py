from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import BlogPost


class BlogAccessTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.author = User.objects.create_user(
            username='mina', password='demo123456', first_name='Mina'
        )
        self.other = User.objects.create_user(
            username='test', password='test123456', first_name='test'
        )
        self.old_post = BlogPost.objects.create(
            title='Old post', text='Old text', owner=self.author
        )
        self.new_post = BlogPost.objects.create(
            title='New post', text='New text', owner=self.author
        )
        # Make the ordering deterministic even if both posts are created in one test run.
        BlogPost.objects.filter(pk=self.new_post.pk).update(
            date_added=timezone.now() + timedelta(seconds=1)
        )
        self.new_post.refresh_from_db()

    def test_homepage_lists_all_posts_newest_first(self):
        response = self.client.get(reverse('blogs:home'))
        self.assertEqual(response.status_code, 200)
        posts = list(response.context['posts'])
        self.assertEqual([post.pk for post in posts], [self.new_post.pk, self.old_post.pk])
        self.assertContains(response, 'Old post')
        self.assertContains(response, 'New post')

    def test_guest_can_read_home_and_detail(self):
        self.assertEqual(self.client.get(reverse('blogs:home')).status_code, 200)
        detail = self.client.get(reverse('blogs:detail', args=[self.old_post.pk]))
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, 'Old text')

    def test_guest_requires_login_for_new_and_edit(self):
        for url in [
            reverse('blogs:new_post'),
            reverse('blogs:edit_post', args=[self.old_post.pk]),
        ]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn('/accounts/login/', response['Location'])

    def test_guest_can_register_and_is_logged_in(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newstudent',
                'password1': 'TestPass12345',
                'password2': 'TestPass12345',
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(get_user_model().objects.filter(username='newstudent').exists())
        self.assertIn('_auth_user_id', self.client.session)

    def test_register_rejects_mismatched_passwords(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'anotherstudent',
                'password1': 'TestPass12345',
                'password2': 'TestPass12346',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(get_user_model().objects.filter(username='anotherstudent').exists())
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_author_can_create_post(self):
        self.client.force_login(self.author)
        response = self.client.post(
            reverse('blogs:new_post'),
            {'title': 'Created by Mina', 'text': 'A new article.'},
        )
        post = BlogPost.objects.get(title='Created by Mina')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(post.owner, self.author)
        self.assertEqual(response['Location'], reverse('blogs:detail', args=[post.pk]))

    def test_author_can_edit_own_post_without_adding_a_new_one(self):
        self.client.force_login(self.author)
        count = BlogPost.objects.count()
        response = self.client.post(
            reverse('blogs:edit_post', args=[self.old_post.pk]),
            {'title': 'Old post edited', 'text': 'Edited text.'},
        )
        self.old_post.refresh_from_db()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.old_post.title, 'Old post edited')
        self.assertEqual(BlogPost.objects.count(), count)

    def test_owner_sees_edit_button_and_guest_does_not(self):
        detail_url = reverse('blogs:detail', args=[self.old_post.pk])
        self.client.force_login(self.author)
        self.assertContains(self.client.get(detail_url), '编辑这篇文章')
        self.client.logout()
        self.assertNotContains(self.client.get(detail_url), '编辑文章')

    def test_other_user_cannot_edit_author_post(self):
        self.client.force_login(self.other)
        edit_url = reverse('blogs:edit_post', args=[self.old_post.pk])
        get_response = self.client.get(edit_url)
        post_response = self.client.post(
            edit_url,
            {'title': 'Hacked', 'text': 'Should not be saved.'},
        )
        self.old_post.refresh_from_db()
        self.assertEqual(get_response.status_code, 403)
        self.assertEqual(post_response.status_code, 403)
        self.assertEqual(self.old_post.title, 'Old post')
        self.assertNotEqual(self.old_post.text, 'Should not be saved.')
