from django.shortcuts import render
from .models import ClothesModel, Brand

def clothes_list(request):
    brand_id = request.GET.get('brand')
    if brand_id:
        # Фильтруем одежду по ID выбранного бренда
        clothes = ClothesModel.objects.filter(brands_name__id=brand_id)
    else:
        clothes = ClothesModel.objects.all()
    
    brands = Brand.objects.all()
    return render(request, 'clothes.html', {
        'clothes': clothes, 
        'brands': brands
    })