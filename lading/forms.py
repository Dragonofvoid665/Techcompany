from django import forms
from django.core.exceptions import ValidationError
from .models import *

class UpgradeForm(forms.ModelForm):
    class Meta:
        model = Upgrade
        fields = '__all__'

    def clean_upgrade_items(self):
        upgrade_items = self.cleaned_data.get('upgrade_items')
        if upgrade_items and len(upgrade_items) >= 6:
            raise ValidationError("Вы не можете выбрать больше 5 элементов")
        return upgrade_items


class OptomForm(forms.ModelForm):
    class Meta:
        model = Optom_buy
        fields = '__all__'

    def clean_optom_buy_items(self):
        optom_buy_items = self.cleaned_data.get('optom_buy_items')
        if optom_buy_items and len(optom_buy_items) >= 5:
            raise ValidationError("Вы не можете выбрать больше 4 элементов")
        return optom_buy_items