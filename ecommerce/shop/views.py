from django.shortcuts import render
from .models import Product
from django.core.paginator import Paginator

# Create your views here.
def index(request):
    product_object = Product.objects.all()
    item_name = request.GET.get('item-name')
    #pour   activer la barre de recherche
    if item_name !='' and item_name is not None:
        product_object = Product.objects.filter(title__icontains=item_name)
    #gestion de la pagination
    paginator = Paginator(product_object, 8)
    page =request.GET.get('page')
    product_object = paginator.get_page(page)
    return render(request, 'shop/index.html', {'product_object': product_object})
#pour plus de details sur les produits
def detail(request, myid):
    product_object = Product.objects.get(id=myid)
    return render(request, 'shop/detail.html', {'product': product_object})

def checkout(request):
    return render(request, 'shop/checkout.html')
