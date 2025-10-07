from django.contrib import admin
from .models import Article, Section, ArticleSection
from .forms import ArticleSectionFormSet


class ArticleSectionInline(admin.TabularInline):
    model = ArticleSection
    formset = ArticleSectionFormSet
    extra = 1
    verbose_name = 'Раздел'
    verbose_name_plural = 'Разделы статьи'

    def get_queryset(self, request):
        # Сначала основной раздел, потом остальные в алфавитном порядке
        qs = super().get_queryset(request)
        return qs.order_by('-is_main', 'section__name')


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']
    list_filter = ['name']


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'pub_date', 'get_main_section']
    list_filter = ['pub_date', 'sections']
    search_fields = ['title', 'content']
    inlines = [ArticleSectionInline]
    readonly_fields = ['pub_date']
    fieldsets = [
        (None, {
            'fields': ['title', 'content', 'image']
        }),
        ('Дата публикации', {
            'fields': ['pub_date'],
            'classes': ['collapse']
        }),
    ]

    def get_main_section(self, obj):
        main_section = obj.get_main_section()
        return main_section.name if main_section else '—'

    get_main_section.short_description = 'Основной раздел'