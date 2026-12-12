from django.db.models import F
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.utils.html import escape
from .models import Question, Choice

STYLE = """
<style>
body{font-family:Segoe UI,sans-serif;background:#0f172a;color:#e2e8f0;max-width:760px;margin:40px auto;padding:20px}
.card{background:#1e293b;border:1px solid #334155;border-radius:10px;padding:20px;margin-bottom:16px}
a{color:#38bdf8;text-decoration:none} a:hover{text-decoration:underline}
button{background:#0284c7;color:#fff;border:none;padding:10px 18px;border-radius:6px;cursor:pointer;font-size:15px}
button:hover{background:#0369a1}
.nav{margin-bottom:20px;display:flex;gap:16px;font-size:14px}
</style>
"""

def index(request):
    questions = Question.objects.order_by("-pub_date")
    items = "".join(
        f'<li><a href="/polls/{q.id}/">{escape(q.question_text)}</a> '
        f'(голосів: {sum(c.votes for c in q.choice_set.all())})</li>'
        for q in questions
    )
    html = f"""<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>Polls – ПР8</title>{STYLE}</head><body>
    <div class="nav"><a href="/polls/">Опитування</a><a href="/admin/">Адмін-панель</a><a href="http://localhost:8001/">Сервіс HelloWorld (8001)</a></div>
    <div class="card"><h1>Опитування (Django + PostgreSQL)</h1>
    <p>Студент: Кобзар Андрій Віталійович, гр. 1КІТС-25Б (Варіант 1)</p>
    <ul>{items}</ul></div></body></html>"""
    return HttpResponse(html)

def detail(request, question_id):
    q = get_object_or_404(Question, pk=question_id)
    err = '<p style="color:#f87171">Оберіть варіант відповіді!</p>' if request.GET.get("err") else ""
    choices = "".join(
        f'<div style="margin:8px 0"><label><input type="radio" name="choice" value="{c.id}"> {escape(c.choice_text)}</label></div>'
        for c in q.choice_set.all()
    )
    csrf = f'<input type="hidden" name="csrfmiddlewaretoken" value="{request.META.get("CSRF_COOKIE", "")}">'
    from django.middleware.csrf import get_token
    token = get_token(request)
    html = f"""<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>{escape(q.question_text)}</title>{STYLE}</head><body>
    <div class="card"><h2>{escape(q.question_text)}</h2>{err}
    <form action="/polls/{q.id}/vote/" method="post">
    <input type="hidden" name="csrfmiddlewaretoken" value="{token}">
    {choices}<br><button type="submit">Проголосувати</button></form>
    <p><a href="/polls/{q.id}/results/">Результати</a> | <a href="/polls/">Назад до списку</a></p></div></body></html>"""
    return HttpResponse(html)

def vote(request, question_id):
    q = get_object_or_404(Question, pk=question_id)
    cid = request.POST.get("choice")
    if not cid:
        return redirect(f"/polls/{q.id}/?err=1")
    Choice.objects.filter(pk=cid, question=q).update(votes=F("votes") + 1)
    return redirect(f"/polls/{q.id}/results/")

def results(request, question_id):
    q = get_object_or_404(Question, pk=question_id)
    rows = "".join(
        f"<li>{escape(c.choice_text)} — <b>{c.votes}</b> голосів</li>"
        for c in q.choice_set.all().order_by("-votes", "id")
    )
    html = f"""<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>Результати</title>{STYLE}</head><body>
    <div class="card"><h2>Результати: {escape(q.question_text)}</h2><ul>{rows}</ul>
    <p><a href="/polls/{q.id}/">Голосувати ще раз</a> | <a href="/polls/">Усі опитування</a> | <a href="http://localhost:8001/">Статистика (8001)</a></p></div></body></html>"""
    return HttpResponse(html)
