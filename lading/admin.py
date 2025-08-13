from django.contrib import admin
from django.contrib.admin import AdminSite
from lading.models import *
from django.utils.html import format_html
from .forms import *

class ImagePreviewMixin:
    def render_image(self, image):
        try:
            return format_html(f'<img src="{image.url}" width="150px" height="150px" />')
        except Exception:
            return "-"
@admin.register(Main_page)
class Main_pageAdmin(ImagePreviewMixin,admin.ModelAdmin):
    list_display = ['id','h_text_en','h_text_de','blue_text_en','blue_text_de','text_en','text_de','picture']
    @admin.display(description="Превью картинки")
    def picture(self, obj):
        return self.render_image(obj.image)  
        
@admin.register(About_us)
class About_usAdmin(ImagePreviewMixin,admin.ModelAdmin):
    list_display = ['id','text_en','text_de','picture1','picture2','picture3']
    @admin.display(description="Превью картинки 1")
    def picture1(self, obj):
        return self.render_image(obj.image_1)   
    @admin.display(description="Превью картинки 2")
    def picture2(self, obj):
        return self.render_image(obj.image_2)  
    @admin.display(description="Превью картинки 3 ")
    def picture3(self, obj):
        return self.render_image(obj.image_3)  


@admin.register(Card)
class CardAdmin(ImagePreviewMixin,admin.ModelAdmin):
    list_display = ['id','name_en','name_de','description_en','description_de','check_box','picture']
    @admin.display(description="Превью картинки")
    def picture(self, obj):
        return self.render_image(obj.image)   
        
@admin.register(Service)
class ServiceAdmin(ImagePreviewMixin,admin.ModelAdmin):
    list_display =['id','picture','title_en','title_de','description_en','description_de']
    @admin.display(description="Превью картинки")
    def picture(self, obj):
        return self.render_image(obj.image)  
        
@admin.register(Main_video)
class Main_video(admin.ModelAdmin):
    list_display = ['id','video']


@admin.register(Tech_Services)
class Tech_ServiceAdmin(ImagePreviewMixin,admin.ModelAdmin):
    list_display = ['id','blue_text_en','blue_text_de','text_en','text_de','picture1','picture2']
    @admin.display(description="Превью картинки")
    def picture1(self, obj):
        return self.render_image(obj.image_1)  
    @admin.display(description="Превью картинки")
    def picture2(self, obj):
        return self.render_image(obj.image_2)  
    
@admin.register(Upgrade_items)
class Upgrade_iteamsAdmin(admin.ModelAdmin):
    
    list_display = ['id','text_en','text_de']

@admin.register(Upgrade)
class UpgraddeAdmin(ImagePreviewMixin,admin.ModelAdmin):
    form = UpgradeForm
    list_display = ['id','picture','blue_text_en','blue_text_de','text_en','text_de']
    filter_horizontal = ('upgrade_items',)
    @admin.display(description="Превью картинки")
    def picture(self, obj):
        return self.render_image(obj.image) 
    
@admin.register(Optom_buy_itmes)
class Optom_Buy_iteamsdmin(admin.ModelAdmin):
    list_display = ['id','text_en','text_de']

@admin.register(Optom_buy)
class Optom_buyAdmin(admin.ModelAdmin):
    form = OptomForm
    list_display = ['id','title_en','title_de','choose_en','choose_de']
    filter_horizontal = ('optom_buy_items', )

@admin.register(Description_of_main_page)
class Description_of_main_pageAdmin(admin.ModelAdmin):
    list_display = ['id','catalog_des_en','catalog_des_de','abembly_to_order_en','abembly_to_order_de','upgrade_des_en','upgrade_des_de']

@admin.register(Office_h4_text)
class Office_h4_textAdmin(admin.ModelAdmin):
    list_display = ['id','text_en','text_de']
    filter_horizontal = ('office_items',)

@admin.register(Office_items)
class Offive_itemsAdmin(admin.ModelAdmin):
    list_display = ['id','text_en','text_de']

@admin.register(Office_service_maintenance)
class Office_service_maintenanceAdmin(admin.ModelAdmin):
    list_display = ['id','title_en','title_de','description_en','description_de','effectiive_en','effectiive_de','p1']
    filter_horizontal = ('office_h4_text',)