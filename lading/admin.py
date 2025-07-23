from django.contrib import admin
from django.contrib.admin import AdminSite
from lading.models import *
from django.utils.html import format_html

@admin.register(Main_page)
class Main_pageAdmin(admin.ModelAdmin):
    list_display = ['id','h_text_ru','h_text_en','h_text_de','blue_text_ru','blue_text_en','blue_text_de','text_ru','text_en','text_de','photo']
    def photo(self, obj: Main_page):
        try:
            return format_html(f'<img src="{obj.image.url}" width="150px" height="150px" />')      
        except:
            return None      
        
@admin.register(About_us)
class About_usAdmin(admin.ModelAdmin):
    list_display = ['id','text_ru','text_en','text_de','picture1','picture2','picture3']
    def picture1(self, obj: About_us):
        try:
            return format_html(f'<img src="{obj.image_1.url}" width="150px" height="150px" />')      
        except:
            return None  
    def picture2(self, obj: About_us):
        try:
            return format_html(f'<img src="{obj.image_2.url}" width="150px" height="150px" />')      
        except:
            return None 
    def picture3(self, obj: About_us):
        try:
            return format_html(f'<img src="{obj.image_3.url}" width="150px" height="150px" />')      
        except:
            return None 

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id','name_ru','name_en','name_de']

@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ['id','name_ru','name_en','name_de','description_ru','description_en','description_de','check_box','photo','category']
    def photo(self, obj: Card):
        try:
            return format_html(f'<img src="{obj.image.url}" width="150px" height="150px" />')      
        except:
            return None 
        
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display =['id','picture','title_ru','title_en','title_de','decription_ru','decription_en','decription_de','icon']
    def picture(self, obj: Service):
        try:
            return format_html(f'<img src="{obj.image.url}" width="150px" height="150px" />')      
        except:
            return None 
        
@admin.register(Main_video)
class Main_video(admin.ModelAdmin):
    list_display = ['id','video']

# Put (заказы)