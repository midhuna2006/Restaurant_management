from django.shortcuts import render,redirect,get_object_or_404
from .models import Food
from django.contrib import messages
# Create your views here.
def food_create(request):
    if request.method=='POST':
        name=request.POST['name']
        category=request.POST['category']
        description=request.POST['description']
        price=request.POST['price']
        food_type=request.POST['food_type']
        availability=request.POST['availability']

        Food.objects.create(
            name=name,
            category=category,
            description=description,
            price=price,
            food_type=food_type,
            availability=availability
        )
        messages.success(request,'Food added succesfully')
        return redirect('food_list')
    return render(request,'foods/food_form.html')

def food_list(request):
    category=request.GET.get('category')
    name=request.GET.get('name')
    foods=Food.objects.all()
    if category:
        foods=foods.filter(category=category)
    if name:
        foods=foods.filter(name__icontains=name)    
    return render(request,'foods/food_list.html',{'foods':foods})
def food_detail(request,pk):
     food=get_object_or_404(id=pk)
     return render(request,'foods/food_detail.html',{'food':food})

def food_update(request,pk):
    food=get_object_or_404(id=pk)
    if request.method=='POST':
        food.name=request.POST['name']
        food.category=request.POST['category']
        food.description=request.POST['description']
        food.price=request.POST['price']
        food.food_type=request.POST['food_type']
        food.availability=request.POST['availability']

        food.save()
        messages.success(request,'Food updated succesfully')
        return redirect('food_list')
    return render(request,'foods/food_update.html',{'food':food})

def food_delete(request,pk):
    food=get_object_or_404(id=pk)
    if request.method=='POST':
        food.delete()
        return redirect ('food_list')
    return render(request,'foods/food_delete.html',{'food':food})


