from django.shortcuts import get_object_or_404, redirect, render
from .models import CafeItem


def item_list(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        price = request.POST.get('price', '').strip()
        category = request.POST.get('category', 'veg')
        description = request.POST.get('description', '').strip()

        if name and price:
            CafeItem.objects.create(
                name=name,
                price=price,
                category=category,
                description=description,
                is_available=True,
            )
        return redirect('cafe:item_list')

    selected_filter = request.GET.get('filter', 'all')
    all_items = CafeItem.objects.all().order_by('-id')

    if selected_filter == 'veg':
        items = all_items.filter(category='veg')
    elif selected_filter == 'non_veg':
        items = all_items.filter(category='non_veg')
    else:
        items = all_items
        selected_filter = 'all'

    context = {
        'items': items,
        'selected_filter': selected_filter,
        'all_count': all_items.count(),
        'veg_count': all_items.filter(category='veg').count(),
        'non_veg_count': all_items.filter(category='non_veg').count(),
    }
    return render(request, 'cafe/cafe_list.html', context)


def item_delete(request, pk):
    item = get_object_or_404(CafeItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('cafe:item_list')
    return render(request, 'cafe/confirm.html', {'item': item})