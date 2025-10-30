from django.shortcuts import render, get_object_or_404

from .models import Sbook

from django.shortcuts import render, redirect
# Create your views here.
def index(request):
    return render(request,'home.html')



def create(request):
    if request.method == 'POST':
        # Extract data from the form manually
        name = request.POST.get('t1')
        author = request.POST.get('t2')
        price = request.POST.get('t3')
        # Create a new Sbook instance and save it
        new_book = Sbook(name=name, author=author, price=price)
        new_book.save()
        return redirect('read')

    # If GET request, just render the empty form
    return render(request, 'home.html')

def read(request):
    books = Sbook.objects.all()  # get all books from DB
    return render(request, 'list.html', {'books': books})

def edit(request, pk):
    instance = get_object_or_404(Sbook, pk=pk)

    if request.method == 'POST':
        # Extract data from request.POST manually
        name = request.POST.get('name')
        author = request.POST.get('author')
        price = request.POST.get('price')

        # Optional: Add validation here if needed

        # Update the instance
        instance.name = name
        instance.author = author
        instance.price = price
        instance.save()

        return redirect('read')

    return render(request, 'editform.html', {'instance': instance})


def delete(request,pk):
    book=Sbook.objects.get(pk=pk)
    book.delete()
    return redirect('read')

