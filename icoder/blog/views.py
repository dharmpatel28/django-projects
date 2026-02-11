from django.shortcuts import render, HttpResponse,redirect
from blog.models import Post,Userresponse
from django.conf import settings
from blog.templatetags import extras

# Create your views here.

def bloghome(request):
    if request.user.is_authenticated:
        allposts = Post.objects.all()   
        context = {'allposts':allposts} 
        return render(request, 'blog/bloghome.html', context)
    
    else:
        return redirect(f"{settings.LOGIN_URL}?next={request.path}")


def blogpost(request, slug):
    if request.user.is_authenticated:
        post = Post.objects.filter(slug=slug)[0] #first or [0] is used to access the first post from database
        
        post.views = post.views + 1
        post.save()
        
        comments= Userresponse.objects.filter(post=post,parent=None) #for comments
        
        replies = Userresponse.objects.filter(post=post).exclude(parent=None)
        replydict = {}  
        for reply in replies:
            if reply.parent.sno not in replydict.keys():
                replydict[reply.parent.sno] = [reply]
            else:
                replydict[reply.parent.sno].append(reply)    

        context = {'post':post, 'comments':comments, 'user':request.user, 'replydict':replydict}
        return render(request, 'blog/blogpost.html', context)

    else:
        return redirect(f"{settings.LOGIN_URL}?next={request.path}")

def postcomment(request):
    if request.method == 'POST':
        comment = request.POST.get('comment')
        user = request.user
        postsno = request.POST.get('postsno')
        post = Post.objects.get(sno=postsno)
        
        parentSno = request.POST.get('parentSno', "")

        if parentSno == "":
            comment = Userresponse(comment=comment ,user=user, post=post)
            comment.save()
        else:
            parent=Userresponse.objects.get(sno=parentSno)
            comment = Userresponse(comment=comment ,user=user, post=post,parent=parent)
            comment.save()

    return redirect(f'/blog/{post.slug}')    

   
