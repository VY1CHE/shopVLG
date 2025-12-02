from django.db import models
from django.urls import reverse

# Бренд 
class Brands(models.Model):
    brandName = models.CharField(max_length=100, unique=True)
    
    
    class Meta:
        verbose_name = 'Производитель'
        verbose_name_plural = 'Производители'
        
    def __str__(self):
        return self.brandName
    
    
# Тип обуви
class TypeSnickers(models.Model):
    typeName = models.CharField(max_length=100, unique=True)
    
    
    class Meta:
        verbose_name = 'Вид обуви'
        verbose_name_plural = 'Виды обуви'
        
    def __str__(self):
        return self.typeName
    
    
# Категория 
class Categorys(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']
        
    def __str__(self):
        return self.name
    
    
# Продукт
class Products(models.Model):
    brand = models.ForeignKey(Brands, on_delete=models.CASCADE)
    category = models.ForeignKey(Categorys, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    size = models.PositiveSmallIntegerField()
    year = models.PositiveIntegerField()
    color = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    
    
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['brand__brandName', 'name']
        
    def __str__(self):
        categoryName = self.category.name if self.category else 'Категория не указана!'
        return f"{self.brand.brandName} {self.name} {self.size} {self.year} {self.color} - {categoryName}"
    
    def get_url(self):
        return reverse('product_detail', kwargs={'pk': self.pk})

# Сезон
class Seasons(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    # квартал года
    quartalChoice = [
        (1, '1 квартал (Зима)'),
        (2, '2 квартал (Весна)'),
        (3, '3 квартал (Лето)'),
        (4, '4 квартал (Осень)')
    ]
    seasonQuartal = models.PositiveIntegerField(choices=quartalChoice, default=1)
    discountPrice = models.PositiveIntegerField(null=True, blank=True)
    
    
    class Meta:
        verbose_name = 'Сезонное предложение'
        verbose_name_plural = 'Сезонные предложения'
        
    def __str__(self):
        productInfo = f"{self.product.brand.brandName} {self.product.name}"
        categoryInfo = self.product.category.name if self.product.category else 'Категория не указана!'
        
        discountInfo = ""
        if self.discountPrice:
            discountInfo = f", Цена со скидкой {self.discountPrice} рублей"
            
        seasonName = dict(self.quartalChoice).get(self.seasonQuartal, 'Неизвсетный квартал!')
        return f"{productInfo} ({seasonName} {discountInfo} - Категория: {categoryInfo})"
    
    
# Комментарий
class Comments(models.Model):
    name = models.CharField(max_length=200)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
        
    def __str__(self):
        return f"{self.name}: {self.comment}"