import pathlib  
from django.http import HttpResponse
from django.shortcuts import render

from visits.models import PageVisit

this_dir = pathlib.Path(__file__).resolve().parent

def home_page_view(request, *args, **kwargs):
    qs_all = PageVisit.objects.all()
    page_qs = PageVisit.objects.filter(path = request.path)

    my_title = "My Page"
    my_context = {
        "page_title": my_title,
        'all_visit_count': qs_all.count(),
        'page_visit_count': page_qs.count(),

    }
    html_template = "home.html"
    PageVisit.objects.create(path = request.path)
    return render(request, html_template, my_context)

def about_page(request, *args, **kwargs):
    qs = PageVisit.objects.all()
    qs_page = PageVisit.objects.filter(path = request.path)
    try:
        precent = (qs_page.count() * 100) / qs.count()
    except: 
        precent = 0
    my_title = "About Page"
    my_context = {
        "page_title": my_title,
        "all_visit_count": qs.count(),
        "page_visit_count": qs_page.count(),
        "page_precent" : precent,
    }
    html_template = "home.html"
    PageVisit.objects.create(path = request.path)
    return render(request, html_template,my_context)

def my_old_home_page_view(request, *args, **kwargs):
    my_title = "My Page"
    my_context = {
        "page_title": my_title
    }
    html_ = """<!DOCTYPE html>
    <html>

    <body>
        <h1>{page_title}</h1>
    </body>
    </html>""".format(**my_context)

    return HttpResponse(html_)