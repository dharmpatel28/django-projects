# i have created this file - dharm

from django.http import HttpResponse  # for showing response in webpage
from django.shortcuts import render


def index(request):
    return render(request, 'index.html')


def analyze(request):
    djtext = request.POST.get('text', 'default')

    removepunc = request.POST.get('removepunc', 'off')
    uppercase = request.POST.get('uppercase', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    extraspaceremover = request.POST.get('extraspaceremover', 'off')
    charcount = request.POST.get('charcount', 'off')

    if removepunc == "on":
        punctuations = '''  .?!@#$%^&*(){}[];':"?,/<>\|-+=_~`  '''
        analyzed = ''

        for char in djtext:
            if char not in punctuations:
                analyzed = analyzed + char
        params = {'analyzed_text': analyzed}

        djtext = analyzed
        # return render(request,'analyze.html',params)

    if uppercase == 'on':
        analyzed = ''
        for char in djtext:
            analyzed = analyzed + char.upper()
        params = {'analyzed_text': analyzed}
        djtext = analyzed
        # return render(request,'analyze.html',params)

    if newlineremover == 'on':
        analyzed = ''
        for char in djtext:
            if char != "\n" and char != "\r":
                analyzed = analyzed + char
        params = {'analyzed_text': analyzed}
        djtext = analyzed
        # return render(request,'analyze.html',params)

    if extraspaceremover == 'on':
        analyzed = ''
        for index, char in enumerate(djtext):
            if not (djtext[index] == ' ' and djtext[index+1] == ' '):
                analyzed = analyzed + char
        params = {'analyzed_text': analyzed}
        djtext = analyzed
        # return render(request,'analyze.html',params)

    if charcount == 'on':
        analyzed = ''
        for index,char in enumerate(djtext):
            analyzed=index
        params = {'analyzed_text': analyzed}
        djtext = analyzed
        # return render(request,'analyze.html',params)

    if (removepunc != "on" and uppercase != 'on' and newlineremover != 'on' and extraspaceremover != 'on' and charcount != 'on'):
        return HttpResponse('error')

    return render(request, 'analyze.html',params)


# def removepunc(request):
#     djtext= request.POST.get('text','default')
#     print(djtext)
#     return HttpResponse(djtext)

# def capfirst(request):
#     return HttpResponse("<h1>'capfirst'</h1>")

# def newlineremove(request):
#     return HttpResponse("<h1>'newlineremove'</h1>")

# def spaceremove(request):
#     return HttpResponse("<h1>'spaceremove'</h1>")

# def charcount(request):
#     return HttpResponse("<h1>'char count'</h1>")
