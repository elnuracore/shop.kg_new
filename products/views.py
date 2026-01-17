from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import models
from .models import Product, Review
from .forms import ReviewForm
from django.contrib.auth.decorators import login_required

@login_required
def delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)
    
    if request.user == review.user:
        product_id = review.product.id
        review.delete()
        messages.success(request, "Review deleted successfully!")
        return redirect('product_detail', id=product_id)
    else:
        messages.error(request, "You can only delete your own reviews!")
        return redirect('product_detail', id=review.product.id)


# products/views.py
def product_list(request):
    query = request.GET.get('s')
    if query:
        # Ищем по полю product_name
        products = Product.objects.filter(product_name__icontains=query)
    else:
        products = Product.objects.all()
    return render(request, 'product/products_list.html', {'products': products})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    reviews = product.reviews.all().order_by('-created_at')
    
    if request.method == 'POST':
        # 这里应该处理评论表单的提交
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            messages.success(request, '评论已添加')
            return redirect('product_detail', id=id)
    else:
        form = ReviewForm()
    
    return render(
        request,
        'products/product_detail.html',
        {'product': product, 'reviews': reviews, 'form': form}
    )

def home(request):
    return render(request, 'products/home.html')

def about(request):
    return render(request, 'products/about.html')

def contact(request):
    return render(request, 'products/contact.html')

def search_view(request):
    query = request.GET.get('s')
    products = Product.objects.filter(title__icontains=query) if query else Product.objects.all()
    return render(request, 'product/products_list.html', {'products': products})
