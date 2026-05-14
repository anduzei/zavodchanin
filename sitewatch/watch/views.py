from django.http import HttpResponse, HttpResponseNotFound, Http404, HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse
from django.template.loader import render_to_string

# Create your views here.

def index(request):
    # t = render_to_string('watch/index3.html')
    # return HttpResponse(t)
    return render(request, 'watch/index3.html')

def about(request):
    return render(request, 'watch/about.html')

def categories(request, cat_id):
    return HttpResponse(f"<h1>categories</h1><p><h2>{cat_id}, int</h2></p>")

def categories_by_slug(request, cat_slug):
    if request.GET:
        print(request.GET)
    # if request.POST:
    #     print(request.POST)
    return HttpResponse(f"<h1>categories</h1><p><h2>{cat_slug}, slug</h2></p>")

def archive(request, year):
    if year > 1000:
#        return redirect('/', permanent=True) #301permanent
#        return redirect(index)
#        return redirect('cats', 'qwerty')
        uri = reverse('cats', args=('dsa',))
        return redirect(uri)
#        return HttpResponseRedirect('/')
    #raise Http404()

    return HttpResponse(f"<h1>archive</h1><p>{year}</p>")

def page_not_found(request, exception):
    return HttpResponseNotFound(f'страница не найдена')

# class WatchConfig(AppConfig):
#     name = 'watch'
#     verbose_name = 'Watch'
#     verbose_name_plural = 'Watch'


#/?name=qweqwe&type=asd

#?cat=django&page=html_request