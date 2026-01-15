from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import mysql.connector

app = FastAPI()

# Pour charger le HTML et le CSS
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


# Connexion simple à MySQL
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Root@1234",  # change ce mot de passe selon ton cas
        database="diplomation_db"
    )


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})


@app.get("/etudiants/{etat}", response_class=HTMLResponse)
async def get_etudiants(etat: str, request: Request):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if etat == "complets":
        cursor.execute("SELECT * FROM etudiants WHERE dossier_complet = TRUE")
    else:
        cursor.execute("SELECT * FROM etudiants WHERE dossier_complet = FALSE")

    etudiants = cursor.fetchall()
    cursor.close()
    conn.close()

    return templates.TemplateResponse("etudiants.html", {
        "request": request,
        "etudiants": etudiants,
        "titre": f"Dossiers {'complets' if etat == 'complets' else 'incomplets'}"
    })
