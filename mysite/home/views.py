from django.http import HttpResponse
from django.shortcuts import render
# def home_view(request):
#     return HttpResponse("<h1>Hello, Django!</h1>")

def home_view(request):
    context = {
        'message': 'Learning Django is fun and easy!'
    }
    return render(request, 'home/home.html', context)
# render() = Django function that loads an HTML file and sends it to the browser.
# 'home/home.html' = the path to your template file.
# context = a dictionary of data you send to the template (message in this case).
def about_view(request):
    return render(request, 'home/about.html')

from django.shortcuts import render
from .forms import NameForm

# Normal form (reloads)
def normal_form_view(request):
    message = ""
    if request.method == "POST":
        form = NameForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['your_name']
            message = f"Hello, {name}! (Normal form submission)"
    else:
        form = NameForm()
    return render(request, "home/normal_form.html", {"form": form, "message": message})
from django.http import JsonResponse
# AJAX form (no reload)
def ajax_form_view(request):
    if request.method == "POST":
        name = request.POST.get('your_name', '')
        return JsonResponse({"message": f"Hello, {name}! (AJAX submission)"})
    return render(request, "home/ajax_form.html")
#JsonResponse is how Django sends data back to JavaScript — in JSON format.