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

class Card_ListSerializers(serializers.ModelSerializer):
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

class Tech_ServicesSerializers(serializers.ModelSerializer):
    class Meta:
        model = Tech_Services
        fields = '__all__'

class Upgrade_itemsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Upgrade_items
        fields = '__all__'

class UpgradeSerializers(serializers.ModelSerializer):
    upgrade_items = Upgrade_itemsSerializers(many=True,read_only=True)
    class Meta:
        model = Upgrade
        fields = '__all__'

class Description_of_main_pageSerializers(serializers.ModelSerializer):
    class Meta:
        model = Description_of_main_page
        fields = '__all__'

class Office_iteamsSerialiers(serializers.ModelSerializer):
    class Meta:
        model = Office_items
        fields = '__all__'

class Office_h4_textSerializers(serializers.ModelSerializer):
    office_items = Office_iteamsSerialiers(many=True,read_only=True)
    class Meta:
        model  = Office_h4_text
        fields = '__all__'

class Office_service_maintenanceSerializers(serializers.ModelSerializer):
    office_h4_text = Office_h4_textSerializers(many=True,read_only=True)
    
    class Meta:
        model = Office_service_maintenance
        fields = '__all__'

class Optom_buy_itemsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Optom_buy_itmes
        fields = '__all__'

class Optom_buySerializers(serializers.ModelSerializer):
    optom_buy_items = Optom_buy_itemsSerializers(many=True,read_only=True)
    class Meta:
        modal = Optom_buy
        fields = '__all__'



# POST(заказы на api)
class SendCategoryPDFSerializer(serializers.Serializer):
    email = serializers.EmailField()
    category = serializers.ChoiceField(choices=['оптом', 'разнос'])