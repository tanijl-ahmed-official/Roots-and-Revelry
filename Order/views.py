from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Order, ReturnOrder

# Create your views here.
def order(request):
    if request.method == 'POST':
        customer_name = request.POST.get('customer_name')
        product_name = request.POST.get('product_name')
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')

        Order.objects.create(
            customer_name=customer_name,
            product_name=product_name,
            quantity=quantity,
            price=price
        )
        messages.success(request, 'Your order has been submitted successfully!')
        return redirect('order')

    return render(request, 'order/order.html')

def order_returns(request):
    if request.method == 'POST':
        order_id = request.POST.get('order_id')
        reason = request.POST.get('reason')

        try:
            order_obj = Order.objects.get(order_id=order_id)
            ReturnOrder.objects.create(
                order=order_obj,
                reason=reason
            )
            messages.success(request, f'Return request for Order #{order_id} has been submitted successfully!')
        except Order.DoesNotExist:
            messages.error(request, f'Sorry! No order was found with ID #{order_id}.')

        return redirect('return_order')

    return render(request, 'order/order_returns.html')