from django.db import models
from django.core.exceptions import ValidationError

class Main_page(models.Model):
    h_text_en = models.TextField(
        blank=False,
        null=False,
        verbose_name='Заголовок главной страницы на английском',
    )
    h_text_de = models.TextField(
        blank=False,
        null=False,
        verbose_name='Заголовок главной страницы на немецком',
    )
    blue_text_en = models.TextField(
        blank=False,
        null=False,
        verbose_name='Текст, который будет синим на английском',
    )
    blue_text_de = models.TextField(
        blank=False,
        null=False,
        verbose_name='Текст, который будет синим на немецком',
    )
    text_en = models.TextField(
        null=False,
        blank=False,
        verbose_name='Текст на английском',
    )
    text_de = models.TextField(
        null=False,
        blank=False,
        verbose_name='Текст на немецком',
    )
    image = models.ImageField(
        upload_to='media/images',
        null=False,
        blank=False,
        verbose_name='Картинка для бэкстейджа',
    )

    def __str__(self):
        return "Главная страница"

class About_us(models.Model):
    text_en = models.TextField(
        blank=False,
        null=False,
        verbose_name='О нас на английском',
    )
    text_de = models.TextField(
        blank=False,
        null=False,
        verbose_name='О нас на немецком',
    )
    image_1 = models.ImageField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинка 1 для О нас',
    )
    image_2 = models.ImageField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинка 2 для О нас',
    )
    image_3 = models.ImageField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинка 3 для О нас',
    )

class Card(models.Model):
    name_en = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        verbose_name='Название на английском',
    )
    name_de = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        verbose_name='Название на немецком',
    )
    description_en = models.TextField(
        null=False,
        blank=False,
        verbose_name='Описание на английском',
        default='put',
    )
    description_de = models.TextField(
        null=False,
        blank=False,
        verbose_name='Описание на немецком',
        default='put',
    )
    check_box = models.BooleanField(
        default=False,
        verbose_name='Наличие',
    )
    image = models.ImageField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинка для карточки',
    )

class Service(models.Model):
    image = models.ImageField(
        upload_to='media/images',
        null=False,
        blank=False,
        verbose_name='Фото сервиса',
    )
    title_en = models.CharField(
        max_length=250,
        blank=False,
        null=False,
        verbose_name='Название на английском',
    )
    title_de = models.CharField(
        max_length=250,
        blank=False,
        null=False,
        verbose_name='Название на немецком',
    )
    description_en = models.TextField(
        null=False,
        blank=False,
        verbose_name='Описание на английском',
        default='put',
    )
    description_de = models.TextField(
        null=False,
        blank=False,
        verbose_name='Описание на немецком',
        default='put',
    )

class Main_video(models.Model):
    video = models.FileField(
        upload_to='media/video',
        verbose_name='Видео',
    )

class Tech_Services(models.Model):
    blue_text_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Синий текст на английском',
    )
    blue_text_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Синий текст на немецком',
    )
    text_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на английском',
    )
    text_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на немецком',
    )
    image_1 = models.FileField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинка 1',
    )
    image_2 = models.FileField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинка 2',
    )

class Upgrade_items(models.Model):
    text_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на английском',
    )
    text_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на немецком',
    )

class Upgrade(models.Model):
    image = models.FileField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинка',
    )
    blue_text_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Синий текст на английском',
    )
    blue_text_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Синий текст на немецком',
    )
    text_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на английском',
    )
    text_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на немецком',
    )
    upgrade_items = models.ManyToManyField(Upgrade_items, blank=False, verbose_name='Элементы улучшения')

class Description_of_main_page(models.Model):
    catalog_des_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Описание каталога на английском',
    )
    catalog_des_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Описание каталога на немецком',
    )
    abembly_to_order_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Сборка на заказ на английском',
    )
    abembly_to_order_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Сборка на заказ на немецком',
    )
    upgrade_des_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Описание улучшений на английском',
    )
    upgrade_des_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Описание улучшений на немецком',
    )

class Office_items(models.Model):
    text_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на английском',
    )
    text_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на немецком',
    )

class Office_h4_text(models.Model):
    text_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на английском',
    )
    text_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на немецком',
    )
    office_items = models.ManyToManyField(Office_items, blank=False, verbose_name='Элементы офиса')


class Office_service_maintenance(models.Model):
    title_en = models.CharField(
        max_length=255,
        null=False,
        blank=False,
        verbose_name='Заголовок на английском',
    )
    title_de = models.CharField(
        max_length=255,
        null=False,
        blank=False,
        verbose_name='Заголовок на немецком',
    )
    description_en = models.TextField(
        blank=False,
        null=False,
        verbose_name='Описание на английском',
        default='put',
    )
    description_de = models.TextField(
        blank=False,
        null=False,
        verbose_name='Описание на немецком',
        default='put',
    )
    effectiive_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Эффективность на английском',
    )
    effectiive_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Эффективность на немецком',
    )
    office_h4_text = models.ManyToManyField(Office_h4_text, blank=False, verbose_name='Тексты H4')
    p1 = models.CharField(
        max_length=255,
        null=False,
        blank=False,
        verbose_name='Параграф 1',
    )

class Optom_buy_itmes(models.Model):
    text_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на английском',
    )
    text_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Текст на немецком',
    )

class Optom_buy(models.Model):
    title_en = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Заголовок на английском',
    )
    title_de = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        verbose_name='Заголовок на немецком',
    )
    choose_en = models.CharField(
        max_length=255,
        null=False,
        blank=False,
        verbose_name='Выбор на английском',
    )
    choose_de = models.CharField(
        max_length=255,
        null=False,
        blank=False,
        verbose_name='Выбор на немецком',
    )
    optom_buy_items = models.ManyToManyField(Optom_buy_itmes, blank=False, verbose_name='Элементы оптовой покупки')

