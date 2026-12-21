from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import BlogPost
from .forms import BlogPostForm

@login_required
def create(request):
    return editor(request,BlogPost(owner=request.user))

@login_required
def edit(request,pk):
    return editor(request,get_object_or_404(BlogPost,pk=pk,owner=request.user))

def editor(request,obj):
    form = BlogPostForm(request.POST if request.method=='POST' else None,instance=obj)
    if form.is_valid():
        form.save()
        return redirect('/')
    heading = 'Редактирование' if obj.pk else 'Новая публикация'
    return render(request,'form.html',dict(form=form,heading=heading))

def index(request):
    return render(request,'index.html',{'posts':BlogPost.objects.select_related('owner')})
