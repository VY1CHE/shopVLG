from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from .models import *
from .forms import *
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View

# Create your views here.
def base_fview(request):
    return render(request, 'app/base.html')

def index_fview(request):
    product = Products.objects.all()
    context = {
        'products': product
    }
    return render(request, 'app/index.html', context)

def contact_fview(request):
    return render(request, 'app/contact.html')

def information_fview(request):
    return render(request, 'app/information.html')

def text_fview(request):
    return render(request, 'app/text.html')

def productId_fview(request, product_id):
    product_ID = get_object_or_404(Products, id=product_id)
    context = {
        'product': product_ID 
    }
    return render(request, 'app/product.html', context)


class AddComment(FormView):
    form_class = CommentsForm
    template_name = 'app/addComment.html'
    success_url = reverse_lazy('urlname_index')

    def form_valid(self, form):
        print(form.cleaned_data['name'])
        Comments.objects.create(
            name = form.cleaned_data['name'],
            comment = form.cleaned_data['comment']
        )
        return super().form_valid(form)
    
    
@method_decorator(csrf_exempt, name='dispatch')
class AddCommentAjax(View):
    def post(self, request):
        try:
            name = request.POST.get('name')
            comment_text = request.POST.get('comment')
            
            if any(char.isdigit() for char in name):
                return JsonResponse({
                    'succes': False,
                    'error': 'Нельзя вводить число в имя'
                })
            # Комментарий
            comment = Comments.objects.create(
                name=name,
                comment=comment_text
            )
            
            return JsonResponse({
                'success': True,
                'message': 'Комментарий добавлен!',
                'comment': {
                    'name': comment.name,
                    'text': comment.comment,
                    'created_at': comment.created_at.strftime('%d.%m.%Y %H:%M') if hasattr(comment, 'created_at') else 'Сейчас'
                }
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False, 
                'error': str(e)
            })

def get_comments(request):
    comments = Comments.objects.all().order_by('-id')[:10]  # Последние 10 комментариев
    comments_list = []
    
    for comment in comments:
        comments_list.append({
            'name': comment.name,
            'text': comment.comment,
            'created_at': comment.created_at.strftime('%d.%m.%Y %H:%M') if hasattr(comment, 'created_at') else 'Недавно'
        })
    
    return JsonResponse({
        'success': True,
        'comments': comments_list
    })
# Информация продукта
def get_product_info(request, product_id):
    try:
        product = get_object_or_404(Products, id=product_id)
        product_data = {
            'id': product.id,
            'name': product.name,
            'brand': product.brand.brandName,
            'category': product.category.name if product.category else 'Без категории',
            'size': product.size,
            'year': product.year,
            'color': product.color,
            'price': product.price,
        }
        return JsonResponse({
            'success': True,
            'product': product_data
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })
# Поиск товаров
def search_products(request):
    try:
        query = request.GET.get('q', '')
        if query:
            products = Products.objects.filter(
                name__icontains=query
            ) | Products.objects.filter(
                brand__brandName__icontains=query
            ) | Products.objects.filter(
                color__icontains=query
            )
        else:
            products = Products.objects.all()[:10]
        
        products_list = []
        for product in products:
            products_list.append({
                'id': product.id,
                'name': product.name,
                'brand': product.brand.brandName,
                'price': product.price,
                'color': product.color,
                'size': product.size,
                'url': f'/product/{product.id}/'
            })
        
        return JsonResponse({
            'success': True,
            'products': products_list,
            'count': len(products_list)
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })