from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.db import connection
from .models import Note


def home(request):
    return render(request, 'pages/home.html')


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password1')
        User.objects.create_user(username=username, password=password)
        login(request, User.objects.get(username=username))
        return redirect('note_list')
    # FLAW 4
    # form = UserCreationForm(request.POST)
    # if form.is_valid():
    #     user = form.save()
    #     login(request, user)
    #     return redirect('note_list')
    # return render(request, 'pages/register.html', {'form': form})
    return render(request, 'pages/register.html')


def note_list(request):
    if not request.user.is_authenticated:
        return redirect('login')
    items = []
    for i in Note.objects.filter(user=request.user):
        items.append((i.id, i.title))
    return render(request, 'pages/note_list.html', {'items': items})


def note_create(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        Note.objects.create(user=request.user, title=request.POST.get('title'), body=request.POST.get('body'))
        return redirect('note_list')
    return render(request, 'pages/note_list.html')


def note_detail(request, pk):
    note = Note.objects.get(pk=pk)
    # FLAW 2
    # note = Note.objects.get(pk=pk, user=request.user)
    return render(request, 'pages/note_list.html', {'note': note})


def note_delete(request, pk):
    note = Note.objects.get(pk=pk)
    # FLAW 2
    # note = Note.objects.get(pk=pk, user=request.user)
    note.delete()
    return redirect('note_list')


def search(request):
    q = request.GET.get('q', '')
    cursor = connection.cursor()
    cursor.execute(f"SELECT id, title FROM pages_note WHERE user_id = {request.user.id} AND title LIKE '%{q}%'")
    # FLAW 1
    # cursor.execute("SELECT id, title FROM pages_note WHERE user_id = %s AND title LIKE %s", [request.user.id, '%' + q + '%'])
    rows = cursor.fetchall()
    return render(request, 'pages/note_list.html', {'items': rows})
