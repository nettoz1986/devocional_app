from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from apscheduler.schedulers.background import BackgroundScheduler
import random, json, datetime, os

# === Configuração base ===
app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Carrega mensagens da base JSON
with open("mensagens.json", "r", encoding="utf-8") as f:
    mensagens = json.load(f)

mensagem_do_dia = random.choice(mensagens)

# === Função que escolhe uma nova mensagem ===
def atualizar_mensagem():
    global mensagem_do_dia
    mensagem_do_dia = random.choice(mensagens)
    print(f"[{datetime.datetime.now()}] Mensagem atualizada: {mensagem_do_dia}")

# === Agendador ===
scheduler = BackgroundScheduler()
scheduler.add_job(atualizar_mensagem, "cron", hour=7, minute=0)  # Executa todo dia às 07:00
scheduler.start()

# === Rota principal ===
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "mensagem": mensagem_do_dia})

# === Execução local (Render ignora essa parte) ===
if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
