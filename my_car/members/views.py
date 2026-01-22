from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages
from .models import Car
from members.models import Register
from datetime import datetime
from django.db.models import Sum

# -------------------- BASIC PAGES --------------------
def index(request):
    return render(request, 'index.html')

def user_home(request):
    return render(request, 'user_home.html')


def pricing(request):
    return render(request, 'pricing.html')



def about(request):
    return render(request, 'about.html')

# -------------------- USER REGISTER --------------------
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        phonenumber = request.POST.get("phonenumber")
        email = request.POST.get("email")

        Register.objects.create(
            username=username,
            password=password,
            phonenumber=phonenumber,
            email=email,
        )
        return render(request, "register.html", {"success": True})

    return render(request, "register.html")

# -------------------- USER LOGIN --------------------
def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = Register.objects.get(username=username, password=password)
            request.session['user_id'] = user.id
            messages.success(request, f"Welcome, {user.username}!")
            return redirect('user_home')
        except Register.DoesNotExist:
            messages.error(request, "Invalid username or password!")
            return render(request, 'login.html', {"error": "Invalid username or password!"})

    return render(request, 'login.html')

# -------------------- LOGOUT --------------------
def logout_view(request):
    request.session.flush()
    return redirect("index")

# -------------------- ADMIN LOGIN --------------------
def admin_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        if username == "admin" and password == "admin123":
            request.session['admin_logged_in'] = True
            return redirect('admin_dashboard')

        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            auth_login(request)
            request.session['admin_logged_in'] = True
            return redirect('admin_dashboard')

        return render(request, 'admin_login.html', {'error': 'Invalid admin credentials'})

    return render(request, 'admin_login.html')

# -------------------- ADMIN DASHBOARD --------------------
def admin_dashboard(request):
    if not request.session.get('admin_logged_in', False):
        return redirect('admin_login')

    total_users = Register.objects.count()
    total_cars = Car.objects.count()
    total_orders=Booking.objects.count()
    total_revenue = Booking.objects.aggregate(total=Sum('total_amount'))['total'] or 0

    return render(request, 'admin_dashboard.html', {
        'total_users': total_users,
        'total_cars': total_cars,
        'total_orders': total_orders,
        'total_amount': total_revenue,   # 👈 VERY IMPORTANT
        'year': 2025
       

        
    })

# -------------------- ADMIN ADD CAR --------------------
def admin_add_car(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        brand = request.POST.get('brand')
        category = request.POST.get('category')
        price_per_day = request.POST.get('price_per_day')
        image = request.FILES.get('image')

        Car.objects.create(
            name=name,
            brand=brand,
            category=category.lower(),
            price_per_day=price_per_day,
            image=image
        )

        messages.success(request, "Car added successfully!")
        return redirect('admin_add_car')

    cars = Car.objects.all()
    return render(request, 'admin_add_car.html', {'cars': cars})

# -------------------- USER CAR PAGE --------------------
def car_list(request):
    category = request.GET.get('category', None)
    if category:
        cars = Car.objects.filter(category=category)
    else:
        cars = Car.objects.all()
    return render(request, 'car.html', {'cars': cars, 'selected_category': category})


def car_page(request):
    category = request.GET.get('category')
    if category:
        cars = Car.objects.filter(category=category)
    else:
        cars = Car.objects.all()
    return render(request, 'car.html', {'cars': cars, 'selected_category': category})



def car_booking(request, car_id):
    car = Car.objects.get(id=car_id)
    return render(request, 'booking.html', {'car': car})

def payment_page(request, car_id):
    from django.shortcuts import render, get_object_or_404
    from .models import Car

    car = get_object_or_404(Car, id=car_id)

    from_date = request.GET.get('from')
    to_date = request.GET.get('to')
    total = request.GET.get('total')

    return render(request, 'payment.html', {
        'car': car,
        'from_date': from_date,
        'to_date': to_date,
        'total': total,
    })


def payment(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    from_date = request.GET.get("from")
    to_date = request.GET.get("to")
    total = request.GET.get("total")

    return render(request, "payment.html", {
        "car": car,
        "from_date": from_date,
        "to_date": to_date,
        "total": total
    })




from .models import Booking

def confirm_payment(request, car_id):
    if request.method == "POST":
        if not request.session.get("user_id"):
            messages.error(request, "Please login first!")
            return redirect("login")

        user = Register.objects.get(id=request.session['user_id'])
        car = get_object_or_404(Car, id=car_id)

        from_date = request.POST.get("from_date")
        to_date = request.POST.get("to_date")
        total = request.POST.get("total")
        payment_method = request.POST.get("payment_method")

        # Save booking in database
        Booking.objects.create(
            user=user,
            car=car,
            from_date=from_date,
            to_date=to_date,
            total_amount=total,
            payment_method=payment_method
        )

        messages.success(request, "Payment Successful! Car Booked.")
        return redirect("/car/")  # redirect to car page

    return redirect("index")




def admin_bookings(request):
    if not request.session.get("admin_logged_in"):
        return redirect("admin_login")

    all_bookings = Booking.objects.select_related("user", "car").order_by("-id")

    return render(request, "admin_bookings.html", {
        "bookings": all_bookings
    })






def admin_delete_car(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    car.delete()
    return redirect('admin_add_car')





def admin_edit_car(request, id):
    car = get_object_or_404(Car, id=id)

    if request.method == "POST":
        car.name = request.POST['name']
        car.brand = request.POST['brand']
        car.category = request.POST['category']
        car.price_per_day = request.POST['price_per_day']

        if 'image' in request.FILES:
            car.image = request.FILES['image']

        car.save()
        return redirect('admin_add_car')

    return render(request, "admin_edit_car.html", {"car": car})





def payment_report(request):
    bookings = Booking.objects.select_related('user', 'car').order_by('id')  # ASCENDING ORDER

    total_revenue = bookings.aggregate(total=Sum('total_amount'))['total'] or 0

    return render(request, 'admin_payment_list.html', {
        'bookings': bookings,
        'total_revenue': total_revenue
    })