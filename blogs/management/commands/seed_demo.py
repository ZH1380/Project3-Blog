from datetime import datetime
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from blogs.models import BlogPost, Profile


class Command(BaseCommand):
    help = 'Create demo accounts and two sample blog posts.'

    def handle(self, *args, **options):
        User = get_user_model()

        author, created = User.objects.get_or_create(username='luozihao')
        author.first_name = '罗梓浩'
        author.email = 'luozihao@example.com'
        author.is_staff = True
        author.is_superuser = True
        author.is_active = True
        author.set_password('admin123456')
        author.save()

        friend, created = User.objects.get_or_create(username='test')
        friend.first_name = 'test'
        friend.is_staff = False
        friend.is_superuser = False
        friend.is_active = True
        friend.set_password('test123456')
        friend.save()

        Profile.objects.get_or_create(user=author)
        Profile.objects.get_or_create(user=friend)

        posts = [
            (
                '欢迎来到我的博客',
                '你好，我是罗梓浩，来自深圳大学人工智能专业。这个博客用来记录我的 Python 学习、课程项目和校园生活，欢迎你通过这个博客了解我。',
            ),
            (
                '最近在做的一个小项目：多模态图文检索',
                '最近我在完成 Python 程序设计课程的 Final Project：使用图像编码器和文本编码器做图文检索。'
                '这个项目让我更直观地理解了向量、矩阵和相似度。\n\n'
                '接下来我会继续记录项目中的一些思考。',
            ),
        ]

        for title, text in posts:
            post, created = BlogPost.objects.get_or_create(
                title=title,
                defaults={'text': text, 'owner': author},
            )
            if not created and post.owner_id != author.pk:
                post.owner = author
                post.save(update_fields=['owner'])

        tz = ZoneInfo('Asia/Shanghai')
        BlogPost.objects.filter(title='欢迎来到我的博客').update(
            date_added=datetime(2026, 12, 25, 9, 30, tzinfo=tz)
        )
        BlogPost.objects.filter(title='最近在做的一个小项目：多模态图文检索').update(
            date_added=datetime(2026, 12, 25, 10, 0, tzinfo=tz)
        )

        self.stdout.write(self.style.SUCCESS(
            'Demo data ready. author=luozihao / admin123456; other=test / test123456'
        ))
