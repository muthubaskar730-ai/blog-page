from django.shortcuts import render,redirect
from django.http import HttpResponse,Http404
from django.urls import reverse
from .models import Post,Contact,AboutUs
from .forms import ContactForm
# posts =[
#     {id:1,'title':'first post','content':'this is the first post content'},
#     {id:2,'title':'second post','content':'this is the second post content'},
#     {id:3,'title':'third post','content':'this is the third post content'},
#     {id:4,'title':'fourth post','content':'this is the fourth post content'},
#     {id:5,'title':'fifth post','content':'this is the fifth post content'},

# ]
#create your views here
def index(request):
    blog_title='latest post'
    posts=Post.objects.all()
    #return HttpResponse('hello world.')
    return render(request,'blog/index.html',{'posts':posts,'blog_title':blog_title})
    # posts = post.object.all()

def detail(request,post_id):
    #return HttpResponse(f"viewing post detail page and id is {post_id}")
    try:
        post = post.objects.get(pk=post_id)
    except post.DoesNotExist:
        raise Http404("post does not exist")
    return render(request,'blog/detail.html',{'post':post})

def old_url_redirect(request):
    return redirect(reverse('blog:new_page_url'))
def new_url_view(request):
    return HttpResponse("this is a new_url page")
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            #manually save to us
            Contact.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message']
            )
            success_messgae = 'your message has been saved in the database!'
            return render(request,'blog/contact.html',{
                'form':ContactForm(), #reset form
                'success_message': success_messgae
            })

    else:
        form = ContactForm()
    return render(request,'blog/contact.html',{'form': form})
def about(request):
    about_content = AboutUs.objects.first()
    if about_content is None or not about_content.content:
        about_content = "Default content goes here." #replace with your desired default string
    else:
        about_content = about_content.content
    return render(request,'blog/about.html',{'about_content':about_content})