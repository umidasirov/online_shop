from django.db import models
from django.contrib.auth.models import User

# Профиль пользователя
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Aватар")
    business = models.BooleanField(default=False, verbose_name="Бизнес аккаунт")

    def __str__(self):
        return self.user.username


# Главная модель товаров
class Product(models.Model):
    TYPE_CHOICES = [
        ('phone', 'Телефон'),
        ('accessory', 'Аксессуар'),
    ]

    name = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    number = models.PositiveIntegerField(verbose_name="Количество на складе")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Тип товара")
    filter = models.CharField(max_length=50, blank=True, null=True, verbose_name="Фильтр/Категория")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products', verbose_name="Автор")

    def __str__(self):
        return f"{self.name} ({self.get_type_display()})"


# Модель для телефонов
class Phone(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name="phone")
    ram = models.CharField(max_length=50, blank=True, null=True)
    storage = models.CharField(max_length=50, blank=True, null=True)
    os = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"Телефон: {self.product.name}"


# Модель для аксессуаров
class Accessory(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name="accessory")
    material = models.CharField(max_length=50, blank=True, null=True)
    compatible_with = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Аксессуар: {self.product.name}"


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="cart")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Корзина {self.user.username}"

    def total_price(self):
        return sum(item.total_price() for item in self.items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    def total_price(self):
        return self.product.price * self.quantity
