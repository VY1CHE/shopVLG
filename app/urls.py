from django.urls import path
from .views import *

urlpatterns = [
    path('', index_fview, name='home'),
    path('base', base_fview, name='base'),
    path('index', index_fview, name='index'),
    path('contact', contact_fview, name='contact'),
    path('information', information_fview, name='information'),
    path('product/<int:pk>/', productId_fview, name='product'),
    path('add-comment', AddComment.as_view(), name='url_comment'),
    path('add-comment-ajax/', AddCommentAjax.as_view(), name='add_comment_ajax'),
    path('get-comments/', get_comments, name='get_comments'),
    path('get-product/<int:product_id>/', get_product_info, name='get_product_info'),
    path('search-products/', search_products, name='search_products'),
    path('text', text_fview, name='text')
]