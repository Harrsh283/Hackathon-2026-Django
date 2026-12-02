from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def skill_tree(request):
    return render(request, 'skill_tree.html')

def stage1(request):
    return render(request, 'stage1.html')