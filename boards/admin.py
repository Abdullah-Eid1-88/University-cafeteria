from django.contrib import admin
from .models import Category, MenuItem, Order, OrderItem


class OrderItemInline(admin.TabularInline): # TabularInline to present in admin on table show
    model = OrderItem
    extra = 1
    fields = ('menu_item', 'quantity', 'subtotal')
    readonly_fields = ('subtotal',)   # i can not change or modefiy 


class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'created_at', 'status', 'total_price')
    list_filter = ('status', 'created_at')
    search_fields = ('customer_name',)
    inlines = [OrderItemInline]   # that allaw tio manae the orderitem from  the modefiy order page without go to other page
    list_per_page = 25

class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_available', 'category')
    list_filter = ('category', 'is_available')
    search_fields = ('name',)
    list_per_page = 25


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    list_per_page = 25


admin.site.register(Category, CategoryAdmin)
admin.site.register(MenuItem, MenuItemAdmin)
admin.site.register(Order, OrderAdmin)





# ////////////////////////
