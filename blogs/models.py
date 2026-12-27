from django.conf import settings
from django.db import models
from django.urls import reverse


class BlogPost(models.Model):
    """One blog article, owned by the user who wrote it."""

    title = models.CharField('标题', max_length=160)
    text = models.TextField('正文')
    date_added = models.DateTimeField('发布时间', auto_now_add=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='blog_posts',
        verbose_name='作者',
    )

    class Meta:
        ordering = ['-date_added', '-pk']
        verbose_name = '博文'
        verbose_name_plural = '博文'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blogs:detail', kwargs={'pk': self.pk})


class Profile(models.Model):
    """Optional user avatar; a missing avatar falls back to the static default."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='用户',
    )
    avatar = models.ImageField('头像', upload_to='avatars/', blank=True, null=True)

    class Meta:
        verbose_name = '用户资料'
        verbose_name_plural = '用户资料'

    def __str__(self):
        return f'{self.user.username} 的资料'
