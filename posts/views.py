from django.shortcuts import render
from.models import post
def post_list(request):
    posts=post.objects.filter(is_published=true)
    return render(request,"posts/post_list.html",{"posts":posts})
# Create your views here.
