from django.shortcuts import render, redirect, get_object_or_404
from .forms import CadastroForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Produto

def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CadastroForm()

    return render(request, 'cadastro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {
                'erro': 'Usuário ou senha inválidos'
            })

    return render(request, 'login.html')

@login_required(login_url='login')
def home(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        quantidade = request.POST.get('quantidade')

        if nome and quantidade:
            Produto.objects.create(
                nome=nome,
                quantidade=int(quantidade),
                usuario=request.user
            )

    produtos = Produto.objects.filter(usuario=request.user)

    return render(request, 'home.html', {
        'produtos': produtos
    })

@login_required(login_url='login')
def remover_produto(request, id):
    produto = get_object_or_404(Produto, id=id, usuario=request.user)
    produto.delete()
    return redirect('home')

def logout_view(request):
    logout(request)
    return redirect('login')