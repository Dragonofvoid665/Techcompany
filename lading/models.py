from django.db import models

class Main_page(models.Model):
    h_text_ru = models.TextField(
        blank=False,
        null=False,
        verbose_name='Заголовка главной страницы на русском',
        )
    h_text_en = models.TextField(
        blank=False,
        null=False,
        verbose_name='Заголовка главной страницы на русском',
        )
    h_text_de = models.TextField(
        blank=False,
        null=False,
        verbose_name='Заголовка главной страницы на русском',
        )
    blue_text_ru = models.TextField(
        blank=False,
        null=False,
        verbose_name='Текст который будет синим на русском',
    )
    blue_text_en = models.TextField(
        blank=False,
        null=False,
        verbose_name='Текст который будет синим на русском',
    )
    blue_text_de = models.TextField(
        blank=False,
        null=False,
        verbose_name='Текст который будет синим на русском',
    )
    text_ru = models.TextField(
        null=False,
        blank=False,
        verbose_name='Текст',
    )
    text_en = models.TextField(
        null=False,
        blank=False,
        verbose_name='Текст',
    )
    text_de = models.TextField(
        null=False,
        blank=False,
        verbose_name='Текст',
    )
    image = models.ImageField(
        upload_to='media/images',
        null=False,
        blank=False,
        verbose_name='Картина Бекстедж',
    )

    def __str__(self):
        return "Главная страница"
class About_us(models.Model):
    text_ru = models.TextField(
        blank=False,
        null=False,
        verbose_name='Про нас на русском',
    )
    text_en = models.TextField(
        blank=False,
        null=False,
        verbose_name='Про нас на en',
    )
    text_de = models.TextField(
        blank=False,
        null=False,
        verbose_name='Про нас на de',
    )
    image_1 = models.ImageField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинки для про нас',
    )
    image_2 = models.ImageField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинки для про нас',
    )
    image_3 = models.ImageField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинки для про нас',
    )

class Category(models.Model):
    name_ru = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        verbose_name='Название котегорий на русском',
    )
    name_en = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        verbose_name='Название котегорий на аглийском',
    )
    name_de = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        verbose_name='Название котегорий на Геранском',
    )

class Card(models.Model):
    name_ru = models.CharField(
        null=False,
        blank=False,
        max_length=250,
        verbose_name='Название на русском'
    )
    name_en = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        verbose_name='Название на аглийском',
    )
    name_de = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        verbose_name='Название на Геранском',
    )
    description_ru = models.TextField(
        null=False,
        blank=False,
    )
    description_en = models.TextField(
        null=False,
        blank=False,
    )
    description_de = models.TextField(
        null=False,
        blank=False,
    )
    check_box = models.BooleanField(
        default=False,
        verbose_name='Наличие'
    )
    image = models.ImageField(
        upload_to='media/images',
        blank=False,
        null=False,
        verbose_name='Картинки для про нас',
    )
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

class Service(models.Model):
    image = models.ImageField(
        upload_to='media/images',
        null=False,
        blank=False,
        verbose_name='Фото Сервиса',
    )
    title_ru = models.CharField(
        max_length=250,
        blank=False,
        null=False,
        verbose_name='Название тайтла на русском',
    )
    title_en = models.CharField(
        max_length=250,
        blank=False,
        null=False,
        verbose_name='Название тайтла на русском',
    )
    title_de = models.CharField(
        max_length=250,
        blank=False,
        null=False,
        verbose_name='Название тайтла на русском',
    )
    decription_ru = models.TextField(
        null=False,
        blank=False,
        verbose_name='Описание на русском',
    )
    decription_en = models.TextField(
        null=False,
        blank=False,
        verbose_name='Описание на русском',
    )
    decription_de = models.TextField(
        null=False,
        blank=False,
        verbose_name='Описание на русском',
    )
    icon = models.FileField(
        upload_to='media/icon',
        verbose_name='Логатип компание',
    )
    
class Main_video(models.Model):
    video = models.FileField(
        upload_to='media/video',
        verbose_name='Видео',
    )

# POST
class Contact_details(models.Model):
    email = models.EmailField(
        null=True,
        blank=True,
        default='-',
    )
    phone_number = models.CharField(
        max_length=25,
        null=True,
        blank=True,
        default='-',
    )