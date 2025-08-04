from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, get_object_or_404
from .models import MenuItem, Category, Order, OrderItem
from django.contrib.auth.decorators import login_required

@login_required   # unallow the unauthorized users to access the page 
def index(request):
    categories = Category.objects.all()
    menu_items = MenuItem.objects.filter(is_available=True)
    
    category_id = request.GET.get('category')
    if category_id and category_id.isdigit():
        menu_items = menu_items.filter(category_id=int(category_id))
        
    drink_category_id = Category.objects.filter(name__in=['Drink', 'مشروب']).first().id if Category.objects.filter(name__in=['Drink', 'مشروب']).exists() else None

    if request.method == 'POST':
        try:
            data = request.POST
            customer_name = data.get('customer_name')
            selected_items = data.getlist('selected_items[]')
            if not customer_name or not selected_items:
                return JsonResponse({'error': 'يرجى إدخال الاسم واختيار أصناف'}, status=400)
            
            order = Order.objects.create(customer_name=customer_name, status='Pending')
            for item_id in selected_items:
                menu_item = MenuItem.objects.get(id=item_id, is_available=True)
                quantity = int(data.get(f'quantity_{item_id}', 1))  # جيب الكمية من الـ form
                OrderItem.objects.create(order=order, menu_item=menu_item, quantity=quantity)
            return JsonResponse({'message': 'تم تسجيل الطلب بنجاح!', 'order_id': order.id}, status=200)
        except MenuItem.DoesNotExist:
            return JsonResponse({'error': 'أحد الأصناف غير متاح'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return render(request, 'index.html', {
        'menu_items': menu_items,
        'categories': categories,
        'selected_category': category_id,
        'drink_category_id': drink_category_id
    })

def order_confirmation(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'order_confirmation.html', {'order': order})
