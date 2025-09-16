from django.shortcuts import render

from datafile.forms import LoginForm

def india(request):
    return render(request,'data1.html')


def indian_tourism(request):
   
    tourist_places = [
        {'name': 'Taj Mahal', 'location': 'Agra'},
        {'name': 'Jaipur City Palace', 'location': 'Jaipur'},
        {'name': 'Kerala Backwaters', 'location': 'Kerala'},
        {'name': 'Goa Beaches', 'location': 'Goa'},
        {'name': 'Varanasi Ghats', 'location': 'Varanasi'}
    ]
    context = {'tourist_places': tourist_places}
    return render(request, 'data2.html', context)


def form(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            return render(request,'form-data.html',{
                 'email': form['email'].value
             })
    else:
        form = LoginForm()
    return render(request,'form.html',{'form':form})