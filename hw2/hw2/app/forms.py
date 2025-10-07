from django import forms
from django.forms import BaseInlineFormSet
from django.core.exceptions import ValidationError
from .models import ArticleSection


class ArticleSectionFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()

        # Проверка наличия хотя бы одного основного раздела
        main_sections_count = 0
        has_non_deleted_form = False

        for form in self.forms:
            if form.cleaned_data and not form.cleaned_data.get('DELETE', False):
                has_non_deleted_form = True
                if form.cleaned_data.get('is_main', False):
                    main_sections_count += 1

        # Проверяем только если есть неудаленные формы
        if has_non_deleted_form:
            if main_sections_count == 0:
                raise ValidationError('Необходимо указать один основной раздел')
            elif main_sections_count > 1:
                raise ValidationError('Основной раздел может быть только один')
