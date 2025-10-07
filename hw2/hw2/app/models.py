from django.db import models
from django.core.exceptions import ValidationError


class Section(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название раздела')
    description = models.TextField(blank=True, verbose_name='Описание')

    class Meta:
        verbose_name = 'Раздел'
        verbose_name_plural = 'Разделы'
        ordering = ['name']

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    content = models.TextField(verbose_name='Содержание')
    pub_date = models.DateTimeField(auto_now_add=True, verbose_name='Дата публикации')
    image = models.ImageField(upload_to='articles/', blank=True, null=True, verbose_name='Изображение')
    sections = models.ManyToManyField(Section, through='ArticleSection', verbose_name='Разделы')

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-pub_date']

    def __str__(self):
        return self.title

    def get_main_section(self):
        """Получить основной раздел статьи"""
        main_section = self.articlesection_set.filter(is_main=True).first()
        return main_section.section if main_section else None


class ArticleSection(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    section = models.ForeignKey(Section, on_delete=models.CASCADE)
    is_main = models.BooleanField(default=False, verbose_name='Основной')

    class Meta:
        verbose_name = 'Раздел статьи'
        verbose_name_plural = 'Разделы статей'
        unique_together = ['article', 'section']

    def clean(self):
        # Проверка, что у статьи только один основной раздел
        if self.is_main:
            existing_main = ArticleSection.objects.filter(
                article=self.article,
                is_main=True
            ).exclude(pk=self.pk)
            if existing_main.exists():
                raise ValidationError('Основной раздел может быть только один')

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.section.name} - {'Основной' if self.is_main else 'Дополнительный'}"