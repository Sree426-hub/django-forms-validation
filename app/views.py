from django.shortcuts import render

# Create your views here.
from app.forms import*
from django.http import HttpResponse


def Contact(request):
    ECDFO=ContactForm()#Empty Contact Django Form Object
    d={'ECDFO':ECDFO}
    if request.method=='POST':
        CDFDO=ContactForm(request.POST)#Contact Django Form Data Object
        if CDFDO.is_valid():
            return HttpResponse(str(CDFDO.cleaned_data))
        else:
            return HttpResponse(str(CDFDO.errors))
    return render(request,'Contact.html',d)