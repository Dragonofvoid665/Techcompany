from rest_framework import serializers
from lading.models import *

class Main_pageSerializers(serializers.ModelSerializer):
    class Meta:
        model = Main_page
        field = '__all__'

class About_usSerializers(serializers.ModelSerializer):
    class Meta:
        model = About_us
        fields = '__all__'

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name_ru','name_en','name_de']

class Card_ListSerializers(serializers.ModelSerializer):
    category = CategorySerializers(read_only=True)
    class Meta:
        model = Card
        fields = ['category','name_ru','name_en','name_de','description_ru','description_en','description_de','check_box']

class Card_detailsSerializers(serializers.ModelSerializer):
    category = CategorySerializers(read_only=True)
    class Meta:
        model = Card
        fields = '__all__'

class ServiceSerializers(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'

class Main_VideoSerializers(serializers.ModelSerializer):
    class Meta:
        model = Main_video
        fields = ['video']

# POST(заказы на api)