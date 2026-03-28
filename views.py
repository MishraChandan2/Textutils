#I have created this file - chandan
import re
import string

from django.http import HttpResponse
from django.shortcuts import render

def index(request):

   # params={'name':'chandan','age':22}
   # return render(request, 'index.html', params)

   return render(request, 'index.html')

# def index(request):
#     return HttpResponse("""<h1>chandan</h1>  <a href='http://google.com'>Google</a>""")

#   you can use ''' ''' or """ """ or "" -> is not handle big line easily

def about(request):
    return HttpResponse("about: chandan")

# def removepunc(request):
#     print(request.GET.get('text','default'))
#     return HttpResponse("remove punctuation")


def analyse(request):
    djtext= (request.POST.get('text','default'))
    removepunc=request.POST.get('removepunc','off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    # print(removepunc)
    # print(djtext)
    if removepunc=='on':
        punctuation='''.,!?:;'"-\(\)[]{}.../'''
        analysed=""
        for char in djtext:
            if char  not in punctuation:
                 analysed+=char
        params={'purpose':'Removed punctuation','analysed_text':analysed}
        djtext=analysed
        # return render(request, 'analyse.html',params)
    if(fullcaps=='on'):
        analysed=""
        for char in djtext:
            analysed+=char.upper()
        params = {'purpose': 'Changed to Upper Case', 'analysed_text': analysed}
        djtext=analysed
       # return render(request, 'analyse.html', params)
    if(newlineremover=='on'):
        analysed = ""
        for char in djtext:
            if char !="\n":
                analysed += char.upper()
        params = {'purpose': 'Remove New Lines', 'analysed_text': analysed}
        djtext=analysed
       # return render(request, 'analyse.html', params)
    # else:
    #     return HttpResponse("error")

    if(newlineremover!='on' and fullcaps!='on' and removepunc!='on'):
        return HttpResponse("error")

    return render(request, 'analyse.html', params)
    # return HttpResponse("remove punctuation")

