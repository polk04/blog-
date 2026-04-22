from django.shortcuts import render, redirect
from .models import User, Role
from .forms import UserForm, RoleForm
from .decorators import login_required, is_director, is_manager

#страница со списком пользователей
@login_required
def users(request):
    #получим всех пользователей из базы
    users = User.objects.all()
    return render(request, 'users.html', {'users': users})

def add_user(request):
    # получили данные. нужно сохранить юзера в базу
    if request.method == "POST":
        # получаем данные из формы
        user = UserForm(request.POST)
        if user.is_valid():
            user.save()
            return redirect('/users/')
    # это простой запрос, нужно показать форму
    else:
        form = UserForm()
    return render(request, "add_user.html", {'form': form})

# главная страница
def index(request):
    # если в сессии сохранён пользователь - переходим на главную страницу
    if request.session.get('user_id'):
        #получим логин пользователя
        u_id = request.session.get('user_id')
        u = User.objects.get(id=u_id)
        # переходим на главную страницу и передаём туда логин
        return render(request, 'index.html',{'user': u})
    # пользователь не авторизован - переходим на форму входа
    else:
        return redirect ('/login/')

# авторизация
def login(request):
    # это get-запрос,нужно показать пустую форму
    if request.method == "GET":
        return render(request, 'login.html')
    # пришли данные, значит нужно проверить логин/пароль
    else:
        login = request.POST.get('login')
        password = request.POST.get('pas')

        # проверим, что пользователь с таким логином вообще существует
        try:
            user = User.objects.get(login=login)
        except User.DoesNotExist:
            return redirect('/login')

        # пользователь есть. проверим его пароль
        if password != user.password:
            return redirect('/login')

        # созраним данные пользователя в сессию
        request.session['user_id'] = user.id
        request.session['login'] = user.login
        return redirect('/')

# выйти из системы
def logout_view(request):
    # очистим все данные в сессии
    request.session.flush()
    return redirect('/login')

# страница только для авторизованных
@login_required
def for_authorized(request):
    return render(request, 'page_for_authorized.html')

#страница только для директоров
@is_director
def for_director(request):
    return render(request, 'page_for_director.html')

#страница только для менеджера
@is_manager
def for_manager(request):
    return render(request, 'page_for_manager.html')
