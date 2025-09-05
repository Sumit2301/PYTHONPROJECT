
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from .models import Contact, Product
from .forms import ProductForm
#Views basically are the logical things which writtens inside
# either classes or inside in functions
#In django all things works according to request and response


def SayHello(request):
    return HttpResponse("Hello This is My first View")
from django.http import HttpResponse

def calculator_view(request):
    html = """
    <html>
    <head><title>Simple Calculator</title></head>
    <body>
        <h2>Simple Calculator</h2>
        <form method="get">
            <input type="number" name="num1" placeholder="Enter first number" required>
            <select name="operation">
                <option value="add">+</option>
                <option value="sub">-</option>
                <option value="mul">*</option>
            </select>
            <input type="number" name="num2" placeholder="Enter second number" required>
            <button type="submit">Calculate</button>
        </form>
    """

    num1 = request.GET.get('num1') #Here taking two values as input
    num2 = request.GET.get('num2')
    operation = request.GET.get('operation')

    if num1 and num2 and operation: #If all three varibales have values means they are not empty
        try:
            n1 = float(num1)
            n2 = float(num2)
            result = "Invalid operation"

            if operation == 'add':
                result = n1 + n2
            elif operation == 'sub':
                result = n1 - n2
            elif operation == 'mul':
                result = n1 * n2

            html += f"<p>Result: <strong>{result}</strong></p>"
        except ValueError:
            html += "<p style='color:red;'>Invalid input. Please enter valid numbers.</p>"

    html += "</body></html>"
    return HttpResponse(html)
#To show HTML file on broswer user ses render
def Day1(request):
    return render(request,"Day1.html")
from django.shortcuts import render

def home(request):
    user_name = request.GET.get("name")  # read from form input
    new_note = request.GET.get("note")   # optional notification

    # Default notifications
    notifications = ["Welcome to MySite!", "Your profile is 90% complete"]

    if new_note:
        notifications.append(new_note)

    context = {
        "user_name": user_name,  # may be None if not given
        "is_premium_user": True,
        "notifications": notifications,
        "features": [
            {
                "icon": "fas fa-laptop-code",
                "color": "blue",
                "title": "Clean Code",
                "description": "We write efficient and maintainable Django code."
            },
            {
                "icon": "fas fa-mobile-alt",
                "color": "green",
                "title": "Responsive Design",
                "description": "Adapts beautifully to all screen sizes."
            },
            {
                "icon": "fas fa-rocket",
                "color": "purple",
                "title": "Performance",
                "description": "Fast-loading, SEO-friendly pages."
            }
        ]
    }
    return render(request, "Home.html", context)

def about(request):
    return render(request, 'About.html')

def contact(request):
    #for getting POST reuqest is needed that means form should SEND a data
    if  request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        message=request.POST.get("message")
        #The code means the Information has been sent to model(database)
        Contact.objects.create(name=name,email=email,message=message)
        return redirect('success')
    return render(request, 'Contact.html')
def success(request):
    return render(request,'success.html')
def dummy(request):
    return render(request,'dummy.html')


@login_required
@permission_required('app_name.can_manage_products', raise_exception=True)
def product_manager(request):
    category_filter = request.GET.get('category', '')
    stock_filter = request.GET.get('in_stock', '')
    search_query = request.GET.get('search', '')

    products = Product.objects.all()

    if category_filter:
        products = products.filter(category=category_filter)
    if stock_filter:
        products = products.filter(in_stock=(stock_filter == 'yes'))
    if search_query:
        products = products.filter(name__icontains=search_query)

    in_stock_count = products.filter(in_stock=True).count()
    out_of_stock_count = products.filter(in_stock=False).count()

    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.created_by = request.user
            product.save()
            messages.success(request, "Product saved successfully!")
            return redirect('product_manager')
    else:
        form = ProductForm()

    context = {
        'products': products,
        'form': form,
        'categories': Product.CATEGORY_CHOICES,
        'selected_category': category_filter,
        'selected_stock': stock_filter,
        'search_query': search_query,
        'in_stock_count': in_stock_count,
        'out_of_stock_count': out_of_stock_count,
    }
    return render(request, 'product_manager.html', context)


@login_required
@permission_required('app_name.can_manage_products', raise_exception=True)
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully!")
            return redirect('product_manager')
    else:
        form = ProductForm(instance=product)

    return render(request, 'edit_product.html', {'form': form})


@login_required
@permission_required('app_name.can_manage_products', raise_exception=True)
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, "Product deleted successfully!")
        return redirect('product_manager')
    return render(request, 'confirm_delete.html', {'product': product})