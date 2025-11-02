from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.views import View
from django.contrib import messages


# ==========================
# ✅ ログアウトビュー
# ==========================
class LogoutViewGET(View):
    def get(self, request):
        logout(request)
        return redirect('/login/')


# ==========================
# ✅ ログインページビュー
# ==========================
def login_page(request):
    """
    メールアドレスとパスワードでログインするビュー。
    POST: ログイン実行
    GET: ログイン画面表示
    """

    # すでにログインしている場合はトップへ
    if request.user.is_authenticated:
        return redirect('/')

    # POSTの場合 → 認証処理
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        print("🔍 入力値:", email, password)  # デバッグ用

        user = authenticate(request, email=email, password=password)
        print("🧩 認証結果:", user)  # デバッグ用

        if user is not None:
            login(request, user)
            return redirect('/')  # ログイン成功後、トップページへ
        else:
            messages.error(request, 'メールアドレスまたはパスワードが正しくありません。')

    # GETまたは失敗時
    return render(request, 'registration/login.html')