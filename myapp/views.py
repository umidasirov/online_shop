from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Profile,Cart,CartItem
from django.contrib.auth import login,logout

# Create your views here.

def homepage(request):
    data = Product.objects.all()
    for i in data:
        if len(i.description)<50:
            print("success")
            i.description.capitalize()
        else:
            i.description = i.description[:60]
            i.description += "..."
    cart = CartItem.objects.filter(cart__user=request.user).count()
    # cart = 3
    return render(request, 'index.html',{"data":data,"cart":cart})

def accessuares(request):
    data = Product.objects.filter(type='accessory')
    for i in data:
        if len(i.description)<50:
            print("success")
            i.description.capitalize()
        else:
            i.description = i.description[:60]
            i.description += "..."
    return render(request, 'accessuares.html',{"data":data})

def phones(request):
    phones = Product.objects.filter(type='phone')
    for i in phones:
        if len(i.description)<50:
            print("success")
            i.description.capitalize()
        else:
            i.description = i.description[:60]
            i.description += "..."
    return render(request, 'phones.html',{"phone":phones})

def contact(request):
    return render(request, 'contact.html')

def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            return redirect('main')
        else:
            return render(request,'login.html',{"error":"Xatolik yuz berdi. Login yoki parol xato!!!"})
    return render(request, 'login.html')

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        business = True if request.POST.get("business") == "on" else False
        avatar = request.FILES.get("avatar")  # для картинки

        # Проверка паролей
        if password1 != password2:
            return render(request, "register.html", {"error": "Пароли не совпадают!"})

        # Проверка уникальности логина
        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Имя пользователя уже занято!"})

        # Создание пользователя
        user = User.objects.create_user(username=username, email=email, password=password1)

        # Создание профиля
        Profile.objects.create(
            user=user,
            phone_number=phone,
            address=address,
            avatar=avatar,
            business=business
        )

        # Логиним нового пользователя
        login(request, user)
        return redirect("main")

    return render(request, "register.html")

def cart(request):
    cart_items = CartItem.objects.filter(cart__user=request.user)
    total_price = sum(item.product.price * item.quantity for item in cart_items)
    return render(request, 'cart.html', {"cart_items": cart_items, "total_price": total_price})

def profile(request):
    users = get_object_or_404(Profile,user__username=request.user)
    order = CartItem.objects.all()
    return render(request, 'profile.html',{"profile":users,"orders":order})
def product_details(request):
    return render(request, 'product_details.html')
def logout_user(request):
    logout(request)
    return redirect('main')
def add_product_to_cart(request, product_id):
    if not request.user.is_authenticated:
        return redirect('login')  # если не авторизован — отправим на логин
    product = get_object_or_404(Product, pk=product_id)
    product.number-=1
    product.save()
    cart_obj, created = Cart.objects.get_or_create(user=request.user)

    # ищем товар в корзине, если он там есть — увеличиваем количество
    cart_item, item_created = CartItem.objects.get_or_create(cart=cart_obj, product=product)
    if not item_created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')

def delete_cart_item(request, item_id):
    if not request.user.is_authenticated:
        return redirect('login')
    cart_item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    product = get_object_or_404(Product,pk=cart_item.product.pk)
    product.number+=cart_item.quantity
    product.save()
    cart_item.delete()
    return redirect('cart')

def increase_cart_product_quality(request, id):
    cart_item = get_object_or_404(CartItem, pk=id, cart__user=request.user)
    product = cart_item.product

    if product.number > 0:  # проверяем, что товар есть на складе
        product.number -= 1
        cart_item.quantity += 1
        product.save()
        cart_item.save()
        return redirect("cart")

def decrease_cart_product_quality(request, id):
    cart_item = get_object_or_404(CartItem, pk=id, cart__user=request.user)
    product = cart_item.product
    if cart_item.quantity>=2:
        if product.number > 0:  # проверяем, что товар есть на складе
            product.number += 1
            cart_item.quantity -= 1
            product.save()
            cart_item.save()
    else:
        product.number += 1
        product.save()
        cart_item.delete()
    return redirect('cart')
def change_address(request):
    if request.method == "POST":
        add = request.POST.get("address")
        user = get_object_or_404(Profile,user__username = request.user)
        user.address = add
        user.save()
        return redirect('profile')
def add_product(request):
    if request.POST:
        if not request.user.profile.business:
            return redirect('main')  # покупатели не могут добавлять
        name = request.POST.get('name')
        number = request.POST.get('number')
        price = request.POST.get("price")
        description = request.POST.get('description')
        image = request.FILES.get('image')
        kategory = request.POST.get('kategory')
        type = request.POST.get('type')

        Product.objects.create(name=name,number=number,price=price,description=description,image=image,filter=kategory,type=type,author=request.user)
        return redirect("profile")
    
def product_detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    return render(request, 'product_details.html', {'product': product})