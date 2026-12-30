from django.shortcuts import render

# Create your views here.
def home(request):
    context={"page_title":"home","welcome_message":"welcome to our django class site."}
    return render(request, "pages/home.html", context)

def about(request):
    context={"page_title":"home","course_name":"django foundation."}
    return render(request, "pages/home.html", context)

