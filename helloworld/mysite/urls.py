from django.db import connection
from django.http import HttpResponse
from django.urls import path
from django.utils.html import escape

def home(request):
    try:
        with connection.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM polls_app_question")
            q_cnt = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*), COALESCE(SUM(votes),0) FROM polls_app_choice")
            c_cnt, v_sum = cur.fetchone()
            cur.execute("""
                SELECT q.question_text, COALESCE(SUM(c.votes),0)
                FROM polls_app_question q
                LEFT JOIN polls_app_choice c ON c.question_id = q.id
                GROUP BY q.id, q.question_text ORDER BY q.id
            """)
            rows = cur.fetchall()
        table = "".join(f"<tr><td>{escape(r[0])}</td><td><b>{r[1]}</b></td></tr>" for r in rows)
        status = "Підключено до спільної БД PostgreSQL"
    except Exception as e:
        q_cnt = c_cnt = v_sum = 0
        table = ""
        status = f"Очікування міграції БД: {escape(str(e))}"

    html = f"""<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>HelloWorld – ПР8</title>
    <style>
    body{{font-family:Segoe UI,sans-serif;background:#0f172a;color:#e2e8f0;max-width:760px;margin:40px auto;padding:20px}}
    .card{{background:#1e293b;border:1px solid #334155;border-radius:10px;padding:20px}}
    table{{width:100%;border-collapse:collapse;margin-top:14px}}
    td,th{{border-bottom:1px solid #334155;padding:10px;text-align:left}}
    a{{color:#38bdf8;text-decoration:none}}
    </style></head><body>
    <div class="card">
    <h1>Hello, World! (Контейнер №2 — порт 8001)</h1>
    <p>Статус: <b>{status}</b></p>
    <p>Питань у БД: <b>{q_cnt}</b> | Варіантів: <b>{c_cnt}</b> | Усього голосів: <b>{v_sum}</b></p>
    <table><tr><th>Питання</th><th>Голосів</th></tr>{table}</table>
    <p style="margin-top:16px"><a href="http://localhost:8000/polls/">Перейти до опитувань (порт 8000)</a></p>
    </div></body></html>"""
    return HttpResponse(html)

urlpatterns = [path("", home)]
