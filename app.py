# =============================================================================
#  BOOK ONE  ·  Application Streamlit — Budget IT & Suivi de Projet MVP
#  Lancement :  streamlit run app.py
#  Dépendances : streamlit, pandas, plotly
# =============================================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import date, timedelta
import math
import copy

# ─────────────────────────────────────────────────────────────────────────────
# CONFIG PAGE
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Book One · Budget IT",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
# CONSTANTES
# ─────────────────────────────────────────────────────────────────────────────
PROJECT_START = date(2026, 5, 5)

# ─────────────────────────────────────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,800;9..144,900&family=JetBrains+Mono:wght@400;500&family=Manrope:wght@300;400;500;600;700&display=swap');

:root {
    --bg:#FAF6EE; --paper:#FFFCF5; --ink:#1A1715; --ink-soft:#4A4540;
    --muted:#8B847B; --amber:#C8541A; --amber-soft:#F4D9B8; --line:#E8DFCE;
    --green:#3A6B3A; --red:#B83A2E; --blue:#2E5984; --warn-bg:#FFF8F0;
}
html,body,.stApp,[class*="css"]{font-family:'Manrope',sans-serif !important;color:var(--ink);}
.stApp{background:var(--bg);}
#MainMenu,footer,header{visibility:hidden;}
.block-container{padding-top:1.2rem !important;max-width:1300px !important;}

.book-header{border-bottom:2px solid var(--ink);padding-bottom:1rem;margin-bottom:2rem;
  display:flex;justify-content:space-between;align-items:flex-end;}
.book-title{font-family:'Fraunces',serif;font-weight:900;font-size:3.8rem;
  line-height:0.95;letter-spacing:-0.04em;color:var(--ink);margin:0;}
.book-title em{font-style:italic;font-weight:400;color:var(--amber);}
.book-sub{font-family:'JetBrains Mono',monospace;font-size:0.75rem;
  text-transform:uppercase;letter-spacing:0.18em;color:var(--muted);margin-top:0.4rem;}
.book-meta{text-align:right;font-family:'JetBrains Mono',monospace;
  font-size:0.72rem;line-height:1.7;color:var(--ink-soft);
  text-transform:uppercase;letter-spacing:0.12em;}
.book-meta strong{color:var(--amber);font-weight:600;}

.stTabs [data-baseweb="tab-list"]{gap:0;background:transparent;border-bottom:1px solid var(--line);}
.stTabs [data-baseweb="tab"]{background:transparent;border-radius:0;padding:0.85rem 1.4rem;
  color:var(--ink-soft);font-family:'Manrope',sans-serif;font-weight:500;font-size:0.92rem;
  border:none;border-bottom:2px solid transparent;margin-bottom:-1px;}
.stTabs [aria-selected="true"]{color:var(--ink) !important;background:transparent !important;
  border-bottom:2px solid var(--amber) !important;font-weight:700;}

.sec-eyebrow{font-family:'JetBrains Mono',monospace;font-size:0.7rem;
  letter-spacing:0.2em;text-transform:uppercase;color:var(--amber);margin-bottom:0.4rem;}
.sec-title{font-family:'Fraunces',serif;font-weight:800;font-size:2.2rem;
  line-height:1.05;letter-spacing:-0.02em;margin:0 0 0.6rem 0;color:var(--ink);}
.sec-title em{font-style:italic;font-weight:400;color:var(--amber);}
.sec-lede{font-size:1.02rem;color:var(--ink-soft);line-height:1.55;max-width:760px;margin-bottom:1.5rem;}

.kpi{background:var(--paper);border:1px solid var(--line);border-radius:4px;
  padding:1.25rem 1.4rem;height:100%;position:relative;}
.kpi::before{content:'';position:absolute;top:0;left:0;width:4px;height:32px;background:var(--amber);}
.kpi-label{font-family:'JetBrains Mono',monospace;font-size:0.66rem;letter-spacing:0.18em;
  text-transform:uppercase;color:var(--muted);margin-bottom:0.5rem;}
.kpi-value{font-family:'Fraunces',serif;font-weight:800;font-size:2.1rem;line-height:1;
  color:var(--ink);letter-spacing:-0.02em;}
.kpi-value.red{color:var(--red);}.kpi-value.grn{color:var(--green);}
.kpi-hint{font-size:0.78rem;color:var(--ink-soft);margin-top:0.4rem;}

.info-box{background:var(--paper);border-left:3px solid var(--amber);
  border-radius:0 4px 4px 0;padding:1rem 1.2rem;margin-bottom:0.8rem;}
.info-box strong{color:var(--amber);font-family:'Fraunces',serif;font-weight:800;}
.info-box p{margin:0.25rem 0 0 0;color:var(--ink-soft);font-size:0.9rem;line-height:1.5;}
.warn-box{background:var(--warn-bg);border-left:3px solid var(--red);
  border-radius:0 4px 4px 0;padding:1rem 1.2rem;margin-bottom:0.8rem;}
.warn-box strong{color:var(--red);}
.warn-box p{margin:0.25rem 0 0 0;color:var(--ink-soft);font-size:0.9rem;line-height:1.5;}

.mm-root{background:var(--ink);color:var(--paper);border-radius:6px;
  padding:1.5rem;text-align:center;margin-bottom:1rem;}
.mm-root .mm-title{font-family:'Fraunces',serif;font-weight:800;font-size:1.5rem;color:var(--paper);}
.mm-root .mm-title em{font-style:italic;color:var(--amber-soft);}
.mm-root .mm-tag{font-family:'JetBrains Mono',monospace;font-size:0.7rem;
  letter-spacing:0.18em;color:var(--amber);text-transform:uppercase;}
.mm-branch{background:var(--paper);border:1px solid var(--line);
  border-top:3px solid var(--amber);border-radius:4px;padding:1rem 1.1rem;height:100%;}
.mm-branch h4{font-family:'Fraunces',serif;font-weight:800;font-size:1.05rem;color:var(--ink);margin:0 0 0.6rem 0;}
.mm-branch ul{margin:0;padding-left:1.1rem;font-size:0.85rem;color:var(--ink-soft);line-height:1.65;}
.mm-branch li::marker{color:var(--amber);}

.team-card{background:var(--paper);border:1px solid var(--line);
  border-radius:4px;padding:1.2rem 1.3rem;height:100%;}
.team-avatar{width:52px;height:52px;border-radius:50%;background:var(--amber);
  color:var(--paper);display:flex;align-items:center;justify-content:center;
  font-family:'Fraunces',serif;font-weight:800;font-size:1.3rem;margin-bottom:0.8rem;}
.team-name{font-family:'Fraunces',serif;font-weight:800;font-size:1.15rem;color:var(--ink);margin:0;}
.team-role{font-size:0.85rem;color:var(--ink-soft);margin:0.2rem 0 0.5rem 0;}
.team-tag{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:0.62rem;
  letter-spacing:0.15em;text-transform:uppercase;padding:0.2rem 0.55rem;
  border-radius:2px;font-weight:600;margin-bottom:0.6rem;}
.tag-cdi{background:#E8E2D4;color:#5C5340;}
.tag-freelance{background:#FCE4D2;color:#8C3F11;}
.tag-alternant{background:#DCE9DA;color:#2E5C30;}
.tag-stagiaire{background:#DCE3EE;color:#2A4A75;}
.team-skills{font-size:0.78rem;color:var(--muted);line-height:1.4;
  border-top:1px dashed var(--line);padding-top:0.55rem;margin-top:0.55rem;}

.risk{background:var(--paper);border:1px solid var(--line);border-left:3px solid;
  border-radius:0 4px 4px 0;padding:0.9rem 1.1rem;margin-bottom:0.7rem;}
.risk.high{border-left-color:var(--red);}.risk.med{border-left-color:var(--amber);}
.risk.low{border-left-color:var(--green);}
.risk-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:0.3rem;}
.risk-title{font-family:'Fraunces',serif;font-weight:700;font-size:0.98rem;color:var(--ink);}
.risk-cat{font-family:'JetBrains Mono',monospace;font-size:0.62rem;letter-spacing:0.15em;
  text-transform:uppercase;color:var(--muted);padding:0.15rem 0.5rem;
  border:1px solid var(--line);border-radius:2px;}
.risk-desc{font-size:0.85rem;color:var(--ink-soft);margin:0.2rem 0 0.4rem 0;line-height:1.45;}
.risk-impact{font-family:'JetBrains Mono',monospace;font-size:0.75rem;color:var(--ink);}
.risk-impact strong{color:var(--red);}

/* ── GANTT EDITOR ── */
.ged-header{background:var(--ink);color:var(--paper);border-radius:4px 4px 0 0;
  padding:0.9rem 1.2rem;display:flex;justify-content:space-between;align-items:center;}
.ged-header h4{font-family:'Fraunces',serif;font-weight:800;font-size:1.05rem;margin:0;color:var(--paper);}
.ged-sub{font-family:'JetBrains Mono',monospace;font-size:0.68rem;color:var(--amber-soft);letter-spacing:0.12em;}
.ged-body{background:var(--paper);border:1px solid var(--line);
  border-top:none;border-radius:0 0 4px 4px;padding:1rem 1.2rem;}
.db{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:0.7rem;
  font-weight:600;letter-spacing:0.1em;padding:0.2rem 0.6rem;border-radius:2px;text-transform:uppercase;}
.db-plus{background:#FCE4D2;color:#8C3F11;}.db-minus{background:#DCE9DA;color:#2E5C30;}
.db-zero{background:#F0EDE6;color:#8B847B;}
.cb{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:0.62rem;
  padding:0.15rem 0.5rem;border-radius:2px;background:rgba(200,84,26,0.12);color:var(--amber);
  border:1px solid rgba(200,84,26,0.3);letter-spacing:0.1em;text-transform:uppercase;}

[data-testid="stMetricValue"]{font-family:'Fraunces',serif !important;font-weight:800 !important;
  color:var(--ink) !important;font-size:1.9rem !important;}
[data-testid="stMetricLabel"]{font-family:'JetBrains Mono',monospace !important;font-size:0.7rem !important;
  letter-spacing:0.15em !important;text-transform:uppercase !important;color:var(--muted) !important;}

.stDataFrame{border:1px solid var(--line);border-radius:4px;}
.div-rule{border:none;border-top:1px solid var(--line);margin:2rem 0 1.5rem 0;}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# ÉQUIPE (6 personnes : 2 CDI, 2 Freelance, 1 Alternant, 1 Stagiaire)
# ─────────────────────────────────────────────────────────────────────────────
TEAM = [
    {"id":"MA","nom":"Marc Aubert",    "role":"Chef de projet / Product Owner","type":"CDI",
     "tjm":580,"expertise":"Pilotage, AMOA, scrum master, MOA-MOE",             "initiales":"MA"},
    {"id":"LK","nom":"Léa Karim",      "role":"Lead Developer Mobile",          "type":"CDI",
     "tjm":620,"expertise":"React Native, architecture mobile, iOS/Android",    "initiales":"LK"},
    {"id":"JD","nom":"Julien Da Costa","role":"Développeur Backend",            "type":"Freelance",
     "tjm":700,"expertise":"Node.js, PostgreSQL, API REST, Stripe",             "initiales":"JD"},
    {"id":"SR","nom":"Sofia Renaud",   "role":"Designer UX/UI",                 "type":"Freelance",
     "tjm":550,"expertise":"Figma, design system, prototypage, tests UX",      "initiales":"SR"},
    {"id":"TM","nom":"Théo Mendes",    "role":"Développeur Full-Stack",         "type":"Alternant",
     "tjm":220,"expertise":"Vue.js, Node.js, géolocalisation, intégration",    "initiales":"TM"},
    {"id":"AL","nom":"Anaïs Lefèvre",  "role":"QA Engineer & Documentation",    "type":"Stagiaire",
     "tjm":110,"expertise":"Tests fonctionnels, automatisation, doc tech",      "initiales":"AL"},
]
TEAM_DICT = {m["id"]: m for m in TEAM}

# ─────────────────────────────────────────────────────────────────────────────
# TÂCHES DE RÉFÉRENCE (plan de base immuable)
# ─────────────────────────────────────────────────────────────────────────────
TASKS_BASE = [
    {"id":"T01","phase":"Cadrage",   "tache":"Spécifications fonctionnelles & user stories",  "owner":"MA","jours":6,"start":0, "complexite":"Moyenne",   "deps":[]},
    {"id":"T02","phase":"Cadrage",   "tache":"Architecture technique & choix de stack",        "owner":"LK","jours":4,"start":0, "complexite":"Haute",     "deps":[]},
    {"id":"T03","phase":"Cadrage",   "tache":"Modélisation base de données",                   "owner":"JD","jours":4,"start":4, "complexite":"Haute",     "deps":["T02"]},
    {"id":"T04","phase":"Cadrage",   "tache":"Plan de tests & stratégie QA",                   "owner":"AL","jours":5,"start":5, "complexite":"Moyenne",   "deps":["T01"]},
    {"id":"T05","phase":"Maquettage","tache":"Wireframes basse fidélité",                      "owner":"SR","jours":6,"start":6, "complexite":"Moyenne",   "deps":["T01"]},
    {"id":"T06","phase":"Maquettage","tache":"Design system & charte graphique",               "owner":"SR","jours":5,"start":12,"complexite":"Moyenne",   "deps":["T05"]},
    {"id":"T07","phase":"Maquettage","tache":"Maquettes haute fidélité (Figma)",               "owner":"SR","jours":8,"start":14,"complexite":"Haute",     "deps":["T06"]},
    {"id":"T08","phase":"Maquettage","tache":"Prototype interactif & tests utilisateurs",      "owner":"SR","jours":4,"start":22,"complexite":"Moyenne",   "deps":["T07"]},
    {"id":"T09","phase":"Backend",   "tache":"Setup infra cloud (AWS) & CI/CD",                "owner":"JD","jours":5,"start":10,"complexite":"Haute",     "deps":["T02"]},
    {"id":"T10","phase":"Backend",   "tache":"API Auth & gestion utilisateurs",                "owner":"JD","jours":6,"start":15,"complexite":"Haute",     "deps":["T09","T03"]},
    {"id":"T11","phase":"Backend",   "tache":"API Catalogue livres & dépôts (scan)",           "owner":"JD","jours":8,"start":21,"complexite":"Haute",     "deps":["T10"]},
    {"id":"T12","phase":"Backend",   "tache":"API Géolocalisation & recherche proximité",      "owner":"TM","jours":6,"start":21,"complexite":"Haute",     "deps":["T10"]},
    {"id":"T13","phase":"Backend",   "tache":"API Favoris & liste de souhaits",                "owner":"TM","jours":4,"start":27,"complexite":"Faible",    "deps":["T11"]},
    {"id":"T14","phase":"Backend",   "tache":"Intégration Stripe & flux de paiement",          "owner":"JD","jours":7,"start":29,"complexite":"Très haute","deps":["T11"]},
    {"id":"T15","phase":"Backend",   "tache":"Système de notifications (push & email)",        "owner":"TM","jours":5,"start":31,"complexite":"Moyenne",   "deps":["T11"]},
    {"id":"T16","phase":"Backend",   "tache":"Messagerie temps réel (WebSocket)",              "owner":"JD","jours":6,"start":36,"complexite":"Haute",     "deps":["T14"]},
    {"id":"T17","phase":"Backend",   "tache":"Confirmation remise main propre & paiement",     "owner":"JD","jours":4,"start":42,"complexite":"Haute",     "deps":["T14","T16"]},
    {"id":"T18","phase":"Frontend",  "tache":"Setup React Native & navigation",                "owner":"LK","jours":4,"start":20,"complexite":"Moyenne",   "deps":["T07"]},
    {"id":"T19","phase":"Frontend",  "tache":"Écrans Auth (inscription / connexion)",          "owner":"LK","jours":5,"start":24,"complexite":"Moyenne",   "deps":["T18","T10"]},
    {"id":"T20","phase":"Frontend",  "tache":"Écran catalogue + mode invité + favoris",        "owner":"LK","jours":8,"start":29,"complexite":"Haute",     "deps":["T19","T11","T12"]},
    {"id":"T21","phase":"Frontend",  "tache":"Écran dépôt de livres (scan ISBN/caméra)",       "owner":"LK","jours":6,"start":37,"complexite":"Très haute","deps":["T20"]},
    {"id":"T22","phase":"Frontend",  "tache":"Écrans paiement, achat 1€ & confirmation",       "owner":"LK","jours":6,"start":43,"complexite":"Haute",     "deps":["T21","T14"]},
    {"id":"T23","phase":"Frontend",  "tache":"Messagerie & écrans notifications",              "owner":"TM","jours":6,"start":43,"complexite":"Moyenne",   "deps":["T15","T16"]},
    {"id":"T24","phase":"Frontend",  "tache":"Liste de souhaits & alertes UX",                 "owner":"TM","jours":4,"start":49,"complexite":"Faible",    "deps":["T13","T23"]},
    {"id":"T25","phase":"Tests",     "tache":"Tests unitaires & intégration (back + front)",   "owner":"AL","jours":8,"start":50,"complexite":"Haute",     "deps":["T17","T22"]},
    {"id":"T26","phase":"Tests",     "tache":"Tests end-to-end & recettes fonctionnelles",     "owner":"AL","jours":6,"start":58,"complexite":"Haute",     "deps":["T25"]},
    {"id":"T27","phase":"Tests",     "tache":"Correctifs & optimisation perf",                 "owner":"LK","jours":5,"start":64,"complexite":"Moyenne",   "deps":["T26"]},
    {"id":"T28","phase":"Production","tache":"Déploiement App Store / Google Play & Go-Live",  "owner":"MA","jours":5,"start":69,"complexite":"Haute",     "deps":["T27"]},
]

PHASE_COLORS = {
    "Cadrage":"#1A1715","Maquettage":"#C8541A","Backend":"#2E5984",
    "Frontend":"#8C3F11","Tests":"#3A6B3A","Production":"#7A2E5C",
}
PHASES_ORDER = list(PHASE_COLORS.keys())
MEMBER_COLORS = {
    "Marc Aubert":"#1A1715","Léa Karim":"#C8541A","Julien Da Costa":"#2E5984",
    "Sofia Renaud":"#7A2E5C","Théo Mendes":"#3A6B3A","Anaïs Lefèvre":"#8C3F11",
}

# ─────────────────────────────────────────────────────────────────────────────
# MOTEUR DE CALCUL — fonctions pures
# ─────────────────────────────────────────────────────────────────────────────

def working_day_to_date(offset_days: int, start: date = PROJECT_START) -> date:
    """Offset jours ouvrés → date calendaire."""
    d = start
    added = 0
    while added < offset_days:
        d += timedelta(days=1)
        if d.weekday() < 5:
            added += 1
    return d


def enrich(tasks: list) -> list:
    """Ajoute fin_offset, debut_date, fin_date à chaque tâche."""
    result = []
    for t in tasks:
        t2 = dict(t)
        t2["fin_offset"] = t2["start"] + t2["jours"] - 1
        t2["debut_date"] = working_day_to_date(t2["start"])
        t2["fin_date"]   = working_day_to_date(t2["fin_offset"])
        result.append(t2)
    return result


def propagate(tasks: list) -> list:
    """
    Propagation en cascade par ordre topologique (les tâches sont déjà triées).
    Règle : start(T) >= max(fin_offset(parent) + 1) pour chaque parent.
    """
    tmap = {t["id"]: dict(t) for t in tasks}
    for t in tasks:
        tid = t["id"]
        if tmap[tid]["deps"]:
            earliest = max(
                tmap[d]["start"] + tmap[d]["jours"]
                for d in tmap[tid]["deps"]
            )
            tmap[tid]["start"] = max(tmap[tid]["start"], earliest)
        tmap[tid]["fin_offset"] = tmap[tid]["start"] + tmap[tid]["jours"] - 1
        tmap[tid]["debut_date"] = working_day_to_date(tmap[tid]["start"])
        tmap[tid]["fin_date"]   = working_day_to_date(tmap[tid]["fin_offset"])
    return [tmap[t["id"]] for t in tasks]


def compute_budget(tasks: list) -> dict:
    """Calcule RH + hors RH + réserve depuis la liste de tâches courante."""
    jh = {m["id"]: 0 for m in TEAM}
    for t in tasks:
        jh[t["owner"]] += t["jours"]

    rh_rows = []
    for m in TEAM:
        rh_rows.append({
            "Poste": f"{m['nom']} — {m['role']}", "Catégorie": "Ressources humaines",
            "Statut": m["type"], "J/H": jh[m["id"]], "TJM (€)": m["tjm"],
            "Montant (€)": jh[m["id"]] * m["tjm"],
        })
    total_rh = sum(r["Montant (€)"] for r in rh_rows)

    autres = [
        {"Poste":"Infra cloud AWS (4 mois)",            "Catégorie":"Infrastructure","Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":4800},
        {"Poste":"Base de données managée (RDS)",       "Catégorie":"Infrastructure","Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":2200},
        {"Poste":"CDN & stockage S3",                   "Catégorie":"Infrastructure","Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":900},
        {"Poste":"Monitoring & logs (Datadog)",         "Catégorie":"Infrastructure","Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":700},
        {"Poste":"Licences Figma / Jira / GitHub",      "Catégorie":"Licences",      "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":1400},
        {"Poste":"Compte Apple Developer + Google Play","Catégorie":"Licences",      "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":250},
        {"Poste":"API Google Maps (géolocalisation)",   "Catégorie":"Licences",      "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":1200},
        {"Poste":"Stripe — frais d'intégration",        "Catégorie":"Licences",      "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":500},
        {"Poste":"Audit sécurité externe",              "Catégorie":"Tests & QA",    "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":3500},
        {"Poste":"Devices de test iOS / Android",       "Catégorie":"Tests & QA",    "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":1800},
        {"Poste":"ASO & visuels App Store",             "Catégorie":"Marketing",     "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":1000},
        {"Poste":"Communication de lancement",          "Catégorie":"Marketing",     "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":2500},
        {"Poste":"Landing page web",                    "Catégorie":"Marketing",     "Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":1500},
    ]
    total_autres = sum(a["Montant (€)"] for a in autres)
    reserve      = round((total_rh + total_autres) * 0.10)
    grand_total  = total_rh + total_autres + reserve

    reserve_row = [{"Poste":"Réserve projet (aléas — 10%)","Catégorie":"Réserve","Statut":"—","J/H":0,"TJM (€)":0,"Montant (€)":reserve}]
    df = pd.DataFrame(rh_rows + autres + reserve_row)
    return {"df":df,"total_rh":total_rh,"total_autres":total_autres,
            "reserve":reserve,"grand_total":grand_total,"jh_map":jh}


# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────────────────────
if "tasks" not in st.session_state:
    st.session_state.tasks = enrich(copy.deepcopy(TASKS_BASE))

BASE_SNAP = enrich(copy.deepcopy(TASKS_BASE))  # immuable, recréé à chaque render

# ─────────────────────────────────────────────────────────────────────────────
# ÉTAT COURANT
# ─────────────────────────────────────────────────────────────────────────────
TASKS      = st.session_state.tasks
TOTAL_JH   = sum(t["jours"] for t in TASKS)
END_OFFSET = max(t["fin_offset"] for t in TASKS)
PROJECT_END= working_day_to_date(END_OFFSET)

BASE_JH    = sum(t["jours"] for t in BASE_SNAP)
BASE_END   = working_day_to_date(max(t["fin_offset"] for t in BASE_SNAP))

BUDGET      = compute_budget(TASKS)
BUDGET_BASE = compute_budget(BASE_SNAP)

base_map = {t["id"]: t for t in BASE_SNAP}

delta_end = (PROJECT_END - BASE_END).days
delta_jh  = TOTAL_JH - BASE_JH
delta_bgt = BUDGET["grand_total"] - BUDGET_BASE["grand_total"]

modified_ids = {
    t["id"] for t in TASKS
    if t["jours"] != base_map[t["id"]]["jours"]
    or t["start"]  != base_map[t["id"]]["start"]
    or t["owner"]  != base_map[t["id"]]["owner"]
}

# ─────────────────────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────────────────────
warn_color = "#B83A2E" if delta_end > 0 else "#C8541A"
end_delta_str = f" (+{delta_end} j)" if delta_end > 0 else (f" ({delta_end} j)" if delta_end < 0 else "")
jh_delta_str  = f" (+{delta_jh})"   if delta_jh  > 0 else (f" ({delta_jh})"   if delta_jh  < 0 else "")
bgt_delta_str = f" (+{delta_bgt:,} €)".replace(",", " ") if delta_bgt > 0 else (f" ({delta_bgt:,} €)".replace(",", " ") if delta_bgt < 0 else "")

st.markdown(f"""
<div class="book-header">
  <div>
    <div class="book-sub">Startup · MVP application mobile · 2026</div>
    <h1 class="book-title">Book<em>One</em></h1>
    <div class="book-sub" style="margin-top:0.5rem;">« Tous les livres à 1 € » — Budget IT & plan de production</div>
  </div>
  <div class="book-meta">
    Début projet · <strong>{PROJECT_START.strftime('%d.%m.%Y')}</strong><br>
    Livraison · <strong style="color:{warn_color};">{PROJECT_END.strftime('%d.%m.%Y')}{end_delta_str}</strong><br>
    Charge · <strong>{TOTAL_JH} J/H{jh_delta_str}</strong><br>
    Budget · <strong>{BUDGET['grand_total']:,} €{bgt_delta_str}</strong>
  </div>
</div>
""".replace(",", " "), unsafe_allow_html=True)

if modified_ids:
    st.markdown(f"""
    <div class="warn-box">
      <strong>⚠️ {len(modified_ids)} tâche(s) modifiée(s) manuellement</strong>
      <p>Livraison décalée de <strong>{delta_end:+d} j</strong> ·
         Surcoût : <strong>{delta_bgt:+,} €</strong>.
         Rendez-vous dans <strong>③ Planification</strong> pour ajuster ou réinitialiser.</p>
    </div>
    """.replace(",", " "), unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# ONGLETS
# ─────────────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "①  Découpage & MindMap",
    "②  Équipe Tech",
    "③  Planification (Gantt)",
    "④  Budget Global",
    "⑤  Dashboard de Suivi",
])

# ═════════════════════════════════════════════════════════════════════════════
# ONGLET 1
# ═════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown("""
    <div class="sec-eyebrow">Onglet 01 · Architecture fonctionnelle</div>
    <h2 class="sec-title">Découpage du projet & <em>mindmap</em></h2>
    <p class="sec-lede">
      Décomposition fine du MVP <strong>BookOne</strong> en 28 tâches réparties sur 6 phases,
      chacune estimée en complexité et jours/homme, avec ses dépendances explicites.
    </p>""", unsafe_allow_html=True)

    st.markdown("""
    <div class="mm-root">
      <div class="mm-tag">Mindmap · Architecture du MVP</div>
      <div class="mm-title">Book<em>One</em> — application mobile</div>
    </div>""", unsafe_allow_html=True)

    # ── Mind Map arborescence horizontale (style XMind) ──────────────────
    def _bez_mm(p0, p1, n=22):
        """Cubic bezier S-curve: horizontal departure, horizontal arrival."""
        cx = (p0[0] + p1[0]) / 2
        xs, ys = [], []
        for _ii in range(n + 1):
            _t2 = _ii / n
            xs.append((1-_t2)**3*p0[0] + 3*(1-_t2)**2*_t2*cx + 3*(1-_t2)*_t2**2*cx + _t2**3*p1[0])
            ys.append((1-_t2)**3*p0[1] + 3*(1-_t2)**2*_t2*p0[1] + 3*(1-_t2)*_t2**2*p1[1] + _t2**3*p1[1])
        return xs + [None], ys + [None]

    _mm_ph = {}
    for _tt in TASKS:
        _mm_ph.setdefault(_tt["phase"], []).append(_tt)

    _TH, _PG = 0.52, 0.80

    def _mm_lay(phases_list):
        res, cy = {}, 0
        for _ph2 in phases_list:
            _tks2 = _mm_ph.get(_ph2, [])
            _gh2 = len(_tks2) * _TH
            res[_ph2] = {
                "y": cy + _gh2 / 2,
                "tasks": [(cy + (_jj + 0.5) * _TH, _tks2[_jj]) for _jj in range(len(_tks2))],
                "jh": sum(_tk2["jours"] for _tk2 in _tks2),
            }
            cy += _gh2 + _PG
        _off2 = (cy - _PG) / 2
        for _ph2 in res:
            res[_ph2]["y"] -= _off2
            res[_ph2]["tasks"] = [(_ty2 - _off2, _tt2) for _ty2, _tt2 in res[_ph2]["tasks"]]
        return res

    # Droite: Cadrage, Backend, Tests  |  Gauche: Maquettage, Frontend, Production
    _r_phs = [PHASES_ORDER[0], PHASES_ORDER[2], PHASES_ORDER[4]]
    _l_phs = [PHASES_ORDER[1], PHASES_ORDER[3], PHASES_ORDER[5]]
    _rl = _mm_lay(_r_phs)
    _ll = _mm_lay(_l_phs)

    _XPR, _XTR = 2.6, 5.3
    _XPL, _XTL = -2.6, -5.3

    fig_mm = go.Figure()
    _ann_mm = [dict(
        x=0, y=0, text="<b>BookOne</b>",
        showarrow=False,
        font=dict(family="Fraunces", size=15, color="#FAF6EE"),
        bgcolor="#1A1715", bordercolor="#C8541A",
        borderwidth=2, borderpad=12,
        xanchor="center", yanchor="middle",
    )]

    for _sd, _lay2, _xph, _xtk, _xanch, _rx in (
        ("right", _rl, _XPR, _XTR, "left",  0.55),
        ("left",  _ll, _XPL, _XTL, "right", -0.55),
    ):
        for _ph3, _dat in _lay2.items():
            _col3 = PHASE_COLORS[_ph3]
            _phy = _dat["y"]
            _ex3, _ey3 = [], []
            _nx3, _ny3, _nh3 = [], [], []

            # Racine → Phase
            _bx3, _by3 = _bez_mm((_rx, 0), (_xph, _phy))
            _ex3 += _bx3; _ey3 += _by3
            _nx3.append(_xph); _ny3.append(_phy)
            _nh3.append(f"<b>{_ph3}</b><br>{len(_dat['tasks'])} tâches · {_dat['jh']} J/H")

            # Label phase — décalé loin du cercle + fond lisible
            _lx3 = _xph + 0.50 if _sd == "right" else _xph - 0.50
            _ann_mm.append(dict(
                x=_lx3, y=_phy, text=f"<b>{_ph3}</b>",
                showarrow=False,
                font=dict(family="Fraunces", size=12, color=_col3),
                xanchor=_xanch, yanchor="middle",
                bgcolor="#FAF6EE", borderpad=4,
            ))

            for _ty3, _tsk in _dat["tasks"]:
                # Phase → Tâche
                _bx4, _by4 = _bez_mm((_xph, _phy), (_xtk, _ty3))
                _ex3 += _bx4; _ey3 += _by4
                _nx3.append(_xtk); _ny3.append(_ty3)
                _own3 = TEAM_DICT[_tsk["owner"]]["nom"]
                _deps3 = ", ".join(_tsk["deps"]) if _tsk["deps"] else "—"
                _nh3.append(
                    f"<b>{_tsk['id']}</b> — {_tsk['tache']}<br>"
                    f"👤 {_own3} · {_tsk['jours']} J/H<br>"
                    f"Complexité : {_tsk['complexite']}<br>"
                    f"Dépendances : {_deps3}"
                )
                _nm3 = _tsk['tache'][:30] + "…" if len(_tsk['tache']) > 30 else _tsk['tache']
                # ID toujours côté nœud : ID · Nom (droite) ou Nom · ID (gauche, aligné à droite)
                _lbl3 = f"{_tsk['id']} · {_nm3}" if _sd == "right" else f"{_nm3} · {_tsk['id']}"
                _tlx3 = _xtk + 0.22 if _sd == "right" else _xtk - 0.22
                _ann_mm.append(dict(
                    x=_tlx3, y=_ty3, text=_lbl3,
                    showarrow=False,
                    font=dict(family="Manrope", size=8.5, color="#4A4540"),
                    xanchor=_xanch, yanchor="middle",
                    bgcolor="#FAF6EE", borderpad=2,
                ))

            fig_mm.add_trace(go.Scatter(
                x=_ex3, y=_ey3, mode="lines",
                line=dict(color=_col3, width=1.8),
                hoverinfo="skip", showlegend=False,
            ))
            fig_mm.add_trace(go.Scatter(
                x=_nx3, y=_ny3, mode="markers",
                marker=dict(
                    size=[12] + [7] * len(_dat["tasks"]),
                    color=_col3,
                    line=dict(color="#FAF6EE", width=1.5),
                ),
                hovertext=_nh3, hoverinfo="text",
                showlegend=False,
            ))

    _all_tys = [_ty4 for _d4 in list(_rl.values()) + list(_ll.values()) for _ty4, _ in _d4["tasks"]]
    _ymn, _ymx = min(_all_tys) - 0.7, max(_all_tys) + 0.7

    fig_mm.update_layout(
        height=max(700, int((_ymx - _ymn) * 62 + 80)),
        paper_bgcolor="#FAF6EE",
        plot_bgcolor="#FFFCF5",
        margin=dict(t=20, l=10, r=10, b=10),
        xaxis=dict(visible=False, range=[-11.0, 11.0]),
        yaxis=dict(visible=False, range=[_ymn, _ymx]),
        annotations=_ann_mm,
        hoverlabel=dict(
            bgcolor="#1A1715", font_color="#FAF6EE",
            font_family="Manrope", font_size=12,
            bordercolor="#C8541A",
        ),
    )
    st.plotly_chart(fig_mm, use_container_width=True)
    st.markdown("""
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.68rem;color:var(--muted);
                margin-top:-0.8rem;margin-bottom:1.2rem;">
      Survolez un nœud pour voir les détails de la tâche
      &nbsp;·&nbsp; Droite : Cadrage / Backend / Tests
      &nbsp;·&nbsp; Gauche : Maquettage / Frontend / Production
    </div>""", unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    with c1:
        st.markdown("""<div class="mm-branch"><h4>📚 Catalogue & dépôts</h4><ul>
          <li>Consultation catalogue de proximité</li><li>Mode invité (sans compte)</li>
          <li>Dépôt de livres (scan ISBN)</li><li>Gestion des favoris</li>
          <li>Liste de souhaits</li><li>Notifications souhait disponible</li>
        </ul></div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""<div class="mm-branch"><h4>💳 Transaction</h4><ul>
          <li>Achat livre à 1 €</li><li>Processus de paiement (Stripe)</li>
          <li>Confirmation remise main propre</li><li>Débit acheteur / crédit startup</li>
          <li>Notification vente</li><li>Cycle paiement sécurisé</li>
        </ul></div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""<div class="mm-branch"><h4>💬 Échange & rdv</h4><ul>
          <li>Messagerie intégrée temps réel</li><li>Géolocalisation utilisateurs</li>
          <li>Recherche par proximité</li><li>Convenir point de rendez-vous</li>
          <li>Notifications push</li>
        </ul></div>""", unsafe_allow_html=True)
    with c4:
        st.markdown("""<div class="mm-branch"><h4>⚙️ Fondations</h4><ul>
          <li>Authentification & comptes</li><li>Architecture cloud (AWS)</li>
          <li>Base de données PostgreSQL</li><li>CI/CD & monitoring</li>
          <li>Tests & sécurité</li><li>Déploiement stores</li>
        </ul></div>""", unsafe_allow_html=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    st.markdown('<div class="sec-eyebrow">Vue radiale · Phases / tâches / J/H</div>', unsafe_allow_html=True)

    df_sun = pd.DataFrame([{"phase":t["phase"],"tache":f"{t['id']} · {t['tache'][:28]}","jours":t["jours"]} for t in TASKS])
    fig_sun = px.sunburst(df_sun, path=["phase","tache"], values="jours", color="phase", color_discrete_map=PHASE_COLORS)
    fig_sun.update_layout(height=500, margin=dict(t=10,l=10,r=10,b=10),
                          paper_bgcolor="#FAF6EE", font=dict(family="Manrope",size=11,color="#1A1715"))
    st.plotly_chart(fig_sun, use_container_width=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    df_t = pd.DataFrame([{
        "ID":t["id"],"Phase":t["phase"],"Tâche":t["tache"],
        "Responsable":TEAM_DICT[t["owner"]]["nom"],
        "J/H":t["jours"],"Complexité":t["complexite"],
        "Dépendances":", ".join(t["deps"]) if t["deps"] else "—",
    } for t in TASKS])
    st.dataframe(df_t, use_container_width=True, hide_index=True, height=600,
                 column_config={"ID":st.column_config.TextColumn(width="small"),
                                "Phase":st.column_config.TextColumn(width="small"),
                                "J/H":st.column_config.NumberColumn(format="%d j",width="small")})

    cA,cB,cC,cD = st.columns(4)
    with cA: st.markdown(f'<div class="kpi"><div class="kpi-label">Tâches</div><div class="kpi-value">{len(TASKS)}</div></div>', unsafe_allow_html=True)
    with cB: st.markdown(f'<div class="kpi"><div class="kpi-label">Phases</div><div class="kpi-value">6</div></div>', unsafe_allow_html=True)
    with cC: st.markdown(f'<div class="kpi"><div class="kpi-label">Total J/H</div><div class="kpi-value">{TOTAL_JH}</div></div>', unsafe_allow_html=True)
    with cD: st.markdown(f'<div class="kpi"><div class="kpi-label">Très haute complexité</div><div class="kpi-value">{sum(1 for t in TASKS if t["complexite"]=="Très haute")}</div></div>', unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# ONGLET 2
# ═════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("""
    <div class="sec-eyebrow">Onglet 02 · Ressources humaines</div>
    <h2 class="sec-title">Équipe tech & <em>affectations</em></h2>
    <p class="sec-lede">
      6 personnes : 2 CDI, 2 freelances, 1 alternant, 1 stagiaire.
      Chacune des 28 tâches est nommément attribuée.
    </p>""", unsafe_allow_html=True)

    cols = st.columns(3)
    for i, m in enumerate(TEAM):
        with cols[i % 3]:
            tc = {"CDI":"tag-cdi","Freelance":"tag-freelance","Alternant":"tag-alternant","Stagiaire":"tag-stagiaire"}[m["type"]]
            st.markdown(f"""<div class="team-card">
              <div class="team-avatar">{m['initiales']}</div>
              <span class="team-tag {tc}">{m['type']} · {m['tjm']} €/j</span>
              <h3 class="team-name">{m['nom']}</h3>
              <div class="team-role">{m['role']}</div>
              <div class="team-skills">{m['expertise']}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    k1,k2,k3,k4 = st.columns(4)
    tc2 = pd.Series([m["type"] for m in TEAM]).value_counts().to_dict()
    with k1: st.metric("Effectif", f"{len(TEAM)} pers.")
    with k2: st.metric("CDI / Freelance", f"{tc2.get('CDI',0)} / {tc2.get('Freelance',0)}")
    with k3: st.metric("Alternant / Stagiaire", f"{tc2.get('Alternant',0)} / {tc2.get('Stagiaire',0)}")
    with k4: st.metric("Coût équipe / jour", f"{sum(m['tjm'] for m in TEAM):,} €".replace(",", " "))

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    fc1,fc2 = st.columns(2)
    with fc1:
        mf = st.selectbox("Filtrer par membre", ["— Tous —"]+[m["nom"] for m in TEAM], key="mf")
    with fc2:
        pf = st.selectbox("Filtrer par phase", ["— Toutes —"]+PHASES_ORDER, key="pf")

    df_af = pd.DataFrame([{
        "ID":t["id"],"Phase":t["phase"],"Tâche":t["tache"],
        "Membre":TEAM_DICT[t["owner"]]["nom"],"Rôle":TEAM_DICT[t["owner"]]["role"],
        "Statut":TEAM_DICT[t["owner"]]["type"],
        "J/H":t["jours"],"Complexité":t["complexite"],
        "Coût (€)":t["jours"]*TEAM_DICT[t["owner"]]["tjm"],
    } for t in TASKS])
    if mf != "— Tous —":   df_af = df_af[df_af["Membre"] == mf]
    if pf != "— Toutes —": df_af = df_af[df_af["Phase"]  == pf]
    st.dataframe(df_af, use_container_width=True, hide_index=True, height=460,
                 column_config={"Coût (€)":st.column_config.NumberColumn(format="%d €"),
                                "J/H":st.column_config.NumberColumn(format="%d j")})

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    df_ch = pd.DataFrame([{"Membre":m["nom"],"J/H":BUDGET["jh_map"][m["id"]]} for m in TEAM]).sort_values("J/H", ascending=True)
    fig_ch = go.Figure(go.Bar(y=df_ch["Membre"],x=df_ch["J/H"],orientation="h",
                               marker=dict(color="#C8541A",line=dict(color="#1A1715",width=1)),
                               text=[f"{j} j" for j in df_ch["J/H"]],textposition="outside",
                               textfont=dict(family="Fraunces",size=12,color="#1A1715")))
    fig_ch.update_layout(height=280,paper_bgcolor="#FAF6EE",plot_bgcolor="#FAF6EE",
                          margin=dict(t=10,l=10,r=40,b=10),
                          font=dict(family="Manrope",size=12,color="#1A1715"),
                          xaxis=dict(title="Jours/homme",gridcolor="#E8DFCE"),yaxis=dict(title=""))
    st.plotly_chart(fig_ch, use_container_width=True)


# ═════════════════════════════════════════════════════════════════════════════
# ONGLET 3 — GANTT INTERACTIF
# ═════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("""
    <div class="sec-eyebrow">Onglet 03 · Calendrier — édition interactive avec propagation en cascade</div>
    <h2 class="sec-title">Planification & <em>Gantt interactif</em></h2>
    <p class="sec-lede">
      Modifie la <strong>durée</strong>, le <strong>début</strong> ou le <strong>responsable</strong>
      de n'importe quelle tâche. Le Gantt se recalcule instantanément <em>en cascade</em> :
      toutes les tâches dépendantes sont décalées automatiquement, le budget se met à jour
      en temps réel, et le header de l'app reflète les écarts vs le plan initial.
    </p>""", unsafe_allow_html=True)

    # ── Métriques live ──────────────────────────────────────────────────────
    m1,m2,m3,m4 = st.columns(4)
    with m1: st.metric("Date de début", PROJECT_START.strftime("%d %b %Y"))
    with m2: st.metric("Livraison estimée", PROJECT_END.strftime("%d %b %Y"),
                       f"{delta_end:+d} j vs plan initial" if delta_end else "= plan initial",
                       delta_color="inverse")
    with m3: st.metric("Total J/H", f"{TOTAL_JH} J/H",
                       f"{delta_jh:+d} J/H" if delta_jh else "= plan initial",
                       delta_color="inverse")
    with m4: st.metric("Budget recalculé", f"{BUDGET['grand_total']:,} €".replace(",", " "),
                       f"{delta_bgt:+,} €".replace(",", " ") if delta_bgt else "= plan initial",
                       delta_color="inverse")

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════
    # ÉDITEUR DE TÂCHE
    # ══════════════════════════════════════════════════════════════════════
    st.markdown('<div class="sec-eyebrow">✏️ Éditeur de tâche — sélectionne, modifie, applique</div>', unsafe_allow_html=True)

    # Sélection
    sel_opts   = [f"{t['id']} · {t['tache']}" for t in TASKS]
    sel_label  = st.selectbox("Tâche à modifier", sel_opts, key="sel_task", label_visibility="collapsed")
    sel_id     = sel_label.split(" · ")[0]
    sel_t      = next(t for t in st.session_state.tasks if t["id"] == sel_id)
    base_t     = base_map[sel_id]
    children   = [t["id"] for t in TASKS if sel_id in t["deps"]]

    # Infos contexte (dépendances)
    ic1,ic2 = st.columns(2)
    with ic1:
        if sel_t["deps"]:
            st.markdown(f'<div style="padding:0.55rem 0.9rem;background:var(--paper);border:1px solid var(--line);border-radius:4px;font-family:\'JetBrains Mono\',monospace;font-size:0.72rem;color:var(--muted);"><span class="cb">dépend de →</span> <strong style="color:var(--ink);">{", ".join(sel_t["deps"])}</strong></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="padding:0.55rem 0.9rem;background:var(--paper);border:1px solid var(--line);border-radius:4px;font-family:\'JetBrains Mono\',monospace;font-size:0.72rem;color:var(--muted);">Tâche sans dépendance — début libre</div>', unsafe_allow_html=True)
    with ic2:
        if children:
            st.markdown(f'<div style="padding:0.55rem 0.9rem;background:rgba(200,84,26,0.05);border:1px solid rgba(200,84,26,0.25);border-radius:4px;font-family:\'JetBrains Mono\',monospace;font-size:0.72rem;color:var(--muted);"><span class="cb">cascade vers →</span> <strong style="color:var(--amber);">{", ".join(children)}</strong></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="padding:0.55rem 0.9rem;background:var(--paper);border:1px solid var(--line);border-radius:4px;font-family:\'JetBrains Mono\',monospace;font-size:0.72rem;color:var(--muted);">Aucune tâche dépendante</div>', unsafe_allow_html=True)

    # Formulaire
    st.markdown(f"""
    <div class="ged-header">
      <h4>{sel_t['id']} · {sel_t['tache']}</h4>
      <div class="ged-sub">Phase : {sel_t['phase']} &nbsp;·&nbsp; Complexité : {sel_t['complexite']}</div>
    </div>
    <div class="ged-body">""", unsafe_allow_html=True)

    e1,e2,e3,e4 = st.columns([1,1,1.5,0.8])

    with e1:
        new_jours = st.number_input("Durée (j ouvrés)", min_value=1, max_value=60,
                                    value=int(sel_t["jours"]), step=1, key=f"nj_{sel_id}")
        dj = new_jours - base_t["jours"]
        bc = "db-plus" if dj > 0 else ("db-minus" if dj < 0 else "db-zero")
        bt = f"+{dj} j" if dj > 0 else (f"{dj} j" if dj < 0 else "= plan")
        st.markdown(f'<span class="db {bc}">{bt}</span>', unsafe_allow_html=True)

    with e2:
        min_s = 0
        if sel_t["deps"]:
            min_s = max(next(t for t in st.session_state.tasks if t["id"]==d)["fin_offset"]+1
                        for d in sel_t["deps"])
        new_start = st.number_input("Début (j depuis J0)", min_value=min_s, max_value=250,
                                    value=int(max(sel_t["start"], min_s)), step=1, key=f"ns_{sel_id}")
        ds = new_start - base_t["start"]
        bc2 = "db-plus" if ds > 0 else ("db-minus" if ds < 0 else "db-zero")
        bt2 = f"+{ds} j" if ds > 0 else (f"{ds} j" if ds < 0 else "= plan")
        st.markdown(f'<span class="db {bc2}">{bt2}</span>', unsafe_allow_html=True)

    with e3:
        owner_names = [m["nom"] for m in TEAM]
        cur_name    = TEAM_DICT[sel_t["owner"]]["nom"]
        new_name    = st.selectbox("Responsable", owner_names, index=owner_names.index(cur_name), key=f"no_{sel_id}")
        new_owner   = next(m["id"] for m in TEAM if m["nom"] == new_name)
        if new_name != TEAM_DICT[base_t["owner"]]["nom"]:
            dc = (TEAM_DICT[new_owner]["tjm"] - TEAM_DICT[base_t["owner"]]["tjm"]) * new_jours
            bc3 = "db-plus" if dc > 0 else "db-minus"
            st.markdown(f'<span class="db {bc3}">Δ coût {dc:+,} €</span>'.replace(",", " "), unsafe_allow_html=True)

    with e4:
        st.markdown("<br>", unsafe_allow_html=True)
        apply = st.button("✓ Appliquer & propager", key=f"apply_{sel_id}",
                          type="primary", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # ── Application + propagation ────────────────────────────────────────
    if apply:
        updated = copy.deepcopy(st.session_state.tasks)
        for t in updated:
            if t["id"] == sel_id:
                t["jours"] = int(new_jours)
                t["start"]  = int(new_start)
                t["owner"]  = new_owner
                break
        st.session_state.tasks = propagate(updated)
        st.rerun()

    # ── Reset ────────────────────────────────────────────────────────────
    rb1,rb2,_ = st.columns([1.2,1.2,4])
    with rb1:
        if st.button("↺ Réinitialiser au plan initial", key="reset", use_container_width=True):
            st.session_state.tasks = enrich(copy.deepcopy(TASKS_BASE))
            st.rerun()
    with rb2:
        if modified_ids:
            st.markdown(f'<div style="padding:0.52rem 0.9rem;background:rgba(200,84,26,0.08);border:1px solid rgba(200,84,26,0.3);border-radius:4px;font-family:\'JetBrains Mono\',monospace;font-size:0.7rem;color:var(--amber);text-align:center;">{len(modified_ids)} tâche(s) modifiée(s)</div>', unsafe_allow_html=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)

    # ── Tableau comparatif ───────────────────────────────────────────────
    st.markdown('<div class="sec-eyebrow">Tableau comparatif · plan initial vs plan courant</div>', unsafe_allow_html=True)
    rows_cmp = []
    for t in TASKS:
        b = base_map[t["id"]]
        rows_cmp.append({
            "ID":t["id"],"Phase":t["phase"],"Tâche":t["tache"],
            "Responsable":TEAM_DICT[t["owner"]]["nom"],
            "J/H":t["jours"],"Δ J/H":t["jours"]-b["jours"],
            "Début (j)":t["start"],"Δ Début":t["start"]-b["start"],
            "Début":t["debut_date"].strftime("%d/%m/%Y"),
            "Fin":t["fin_date"].strftime("%d/%m/%Y"),
            "✏️":"✏️" if t["id"] in modified_ids else "",
        })
    df_cmp = pd.DataFrame(rows_cmp)
    st.dataframe(df_cmp, use_container_width=True, hide_index=True, height=480,
                 column_config={
                     "Δ J/H":   st.column_config.NumberColumn(format="%+d",width="small"),
                     "Δ Début": st.column_config.NumberColumn(format="%+d",width="small"),
                     "J/H":     st.column_config.NumberColumn(format="%d j",width="small"),
                     "✏️":      st.column_config.TextColumn(width="small"),
                 })

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)

    # ── Options Gantt ────────────────────────────────────────────────────
    go1,go2 = st.columns(2)
    with go1: gcol = st.radio("Coloration", ["Par phase","Par membre"], horizontal=True, key="gcol")
    with go2: show_dep = st.checkbox("Afficher les dépendances (flèches)", value=True, key="sdep")

    # ── Construction Gantt via px.timeline (gestion native des dates) ────
    task_labels = [f"{t['id']} · {t['tache']}" for t in TASKS]

    if gcol == "Par phase":
        color_field = "Phase"
        color_map   = PHASE_COLORS
    else:
        color_field = "Responsable"
        color_map   = MEMBER_COLORS

    all_starts = [t["debut_date"] for t in TASKS + BASE_SNAP]
    all_ends   = [t["fin_date"]   for t in TASKS + BASE_SNAP]
    x_min_iso  = (min(all_starts) - timedelta(days=2)).isoformat()
    x_max_iso  = (max(all_ends)   + timedelta(days=8)).isoformat()

    # ── Couche 1 : plan initial en gris clair ────────────────────────────
    df_base_g = pd.DataFrame([{
        "Tâche": f"{t['id']} · {t['tache']}",
        "Début": t["debut_date"],
        "Fin":   t["fin_date"] + timedelta(days=1),
    } for t in BASE_SNAP])

    fig_g = px.timeline(df_base_g, x_start="Début", x_end="Fin", y="Tâche")
    for trace in fig_g.data:
        trace.update(
            showlegend=False, hoverinfo="skip", opacity=0.45,
            marker=dict(color="rgba(200,185,160,1)", line=dict(width=0)),
        )

    # ── Couche 2 : plan courant coloré ───────────────────────────────────
    df_curr_g = pd.DataFrame([{
        "Tâche":       f"{t['id']} · {t['tache']}",
        "Début":       t["debut_date"],
        "Fin":         t["fin_date"] + timedelta(days=1),
        color_field:   t["phase"] if gcol == "Par phase" else TEAM_DICT[t["owner"]]["nom"],
        "J/H":         t["jours"],
        "Responsable": TEAM_DICT[t["owner"]]["nom"],
        "Phase":       t["phase"],
        "Modifié":     "✏️ Modifié" if t["id"] in modified_ids else "",
    } for t in TASKS])

    fig_curr = px.timeline(
        df_curr_g,
        x_start="Début", x_end="Fin", y="Tâche",
        color=color_field,
        color_discrete_map=color_map,
        hover_data={
            "J/H": True, "Responsable": True, "Phase": True,
            "Modifié": True, "Début": False, "Fin": False, "Tâche": False,
        },
    )
    for trace in fig_curr.data:
        fig_g.add_trace(trace)

    # ── Mise en page ─────────────────────────────────────────────────────
    fig_g.update_yaxes(
        autorange="reversed",
        categoryorder="array",
        categoryarray=task_labels,
        title="", tickfont=dict(size=10),
    )
    fig_g.update_layout(
        height=900,
        paper_bgcolor="#FAF6EE", plot_bgcolor="#FFFCF5",
        font=dict(family="Manrope", size=10, color="#1A1715"),
        margin=dict(t=35, l=10, r=20, b=10),
        xaxis=dict(
            range=[x_min_iso, x_max_iso],
            title="Calendrier", gridcolor="#E8DFCE", showgrid=True,
            tickfont=dict(family="JetBrains Mono", size=9),
        ),
        legend=dict(
            orientation="h", yanchor="bottom", y=1.01, xanchor="left", x=0,
            font=dict(family="Manrope", size=10), bgcolor="rgba(0,0,0,0)",
            title_text=gcol + " :",
        ),
        bargap=0.15,
    )

    # ── Contour ambré sur les tâches modifiées ────────────────────────────
    # On superpose une couche transparente avec uniquement le contour
    if modified_ids:
        df_mod = pd.DataFrame([{
            "Tâche": f"{t['id']} · {t['tache']}",
            "Début": t["debut_date"],
            "Fin":   t["fin_date"] + timedelta(days=1),
        } for t in TASKS if t["id"] in modified_ids])
        fig_mod = px.timeline(df_mod, x_start="Début", x_end="Fin", y="Tâche")
        for trace in fig_mod.data:
            trace.update(
                showlegend=False, hoverinfo="skip",
                marker=dict(
                    color="rgba(0,0,0,0)",
                    line=dict(color="#F4841E", width=3),
                ),
            )
            fig_g.add_trace(trace)

    # Lignes verticales de fin de phase — add_shape + add_annotation séparés
    # (add_vline avec annotation plante sur go.Bar + axe date dans Plotly récent)
    for ph in PHASES_ORDER:
        ph_t = [t for t in TASKS if t["phase"] == ph]
        if ph_t:
            ph_end_iso = (max(t["fin_date"] for t in ph_t) + timedelta(days=1)).isoformat()
            fig_g.add_shape(
                type="line", xref="x", yref="paper",
                x0=ph_end_iso, x1=ph_end_iso, y0=0, y1=1,
                line=dict(color="#8B847B", width=0.8, dash="dot"),
            )
            fig_g.add_annotation(
                x=ph_end_iso, y=1.01, xref="x", yref="paper",
                text=ph, showarrow=False,
                font=dict(family="JetBrains Mono", size=8, color="#8B847B"),
                xanchor="left",
            )

    # Ligne "aujourd'hui"
    today_iso = date.today().isoformat()
    fig_g.add_shape(
        type="line", xref="x", yref="paper",
        x0=today_iso, x1=today_iso, y0=0, y1=1,
        line=dict(color="#C8541A", width=1.5, dash="dash"),
    )
    fig_g.add_annotation(
        x=today_iso, y=1.01, xref="x", yref="paper",
        text="Aujourd'hui", showarrow=False,
        font=dict(family="JetBrains Mono", size=9, color="#C8541A"),
        xanchor="right",
    )

    # Flèches dépendances — x en string ISO, ax aussi
    if show_dep:
        tmap2 = {t["id"]: t for t in TASKS}
        for t in TASKS:
            for dep in t["deps"]:
                if dep in tmap2:
                    s = tmap2[dep]
                    fig_g.add_annotation(
                        x=t["debut_date"].isoformat(),
                        y=f"{t['id']} · {t['tache']}",
                        ax=(s["fin_date"] + timedelta(days=1)).isoformat(),
                        ay=f"{s['id']} · {s['tache']}",
                        xref="x", yref="y", axref="x", ayref="y",
                        showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=1,
                        arrowcolor="rgba(200,84,26,0.5)",
                    )

    st.plotly_chart(fig_g, use_container_width=True)

    st.markdown("""
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.68rem;color:var(--muted);
                margin-top:-0.5rem;margin-bottom:1rem;">
      ▓ Barre claire = plan initial &nbsp;|&nbsp; Barre pleine = plan courant
      &nbsp;|&nbsp; <span style="color:var(--amber);">Contour ambré</span> = tâche modifiée
    </div>""", unsafe_allow_html=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)

    # ── Vision phases ────────────────────────────────────────────────────
    st.markdown('<div class="sec-eyebrow">Vision condensée · phases</div>', unsafe_allow_html=True)
    ph_rows = []
    for ph in PHASES_ORDER:
        ph_t = [t for t in TASKS if t["phase"]==ph]
        if ph_t:
            ph_rows.append({"Phase":ph,
                             "Début":min(t["debut_date"] for t in ph_t),
                             "Fin":max(t["fin_date"] for t in ph_t)+timedelta(days=1),
                             "Nb tâches":len(ph_t),"J/H":sum(t["jours"] for t in ph_t)})
    df_ph = pd.DataFrame(ph_rows)
    fig_ph = px.timeline(df_ph, x_start="Début", x_end="Fin", y="Phase",
                         color="Phase", color_discrete_map=PHASE_COLORS,
                         hover_data={"Nb tâches":True,"J/H":True})
    fig_ph.update_yaxes(autorange="reversed",title="",
                        categoryorder="array",categoryarray=list(reversed(PHASES_ORDER)))
    fig_ph.update_layout(height=250,showlegend=False,paper_bgcolor="#FAF6EE",plot_bgcolor="#FFFCF5",
                          font=dict(family="Manrope",size=12,color="#1A1715"),
                          margin=dict(t=10,l=10,r=10,b=10),xaxis=dict(gridcolor="#E8DFCE"))
    st.plotly_chart(fig_ph, use_container_width=True)
    st.dataframe(df_ph, use_container_width=True, hide_index=True)


# ═════════════════════════════════════════════════════════════════════════════
# ONGLET 4 — BUDGET (dynamique)
# ═════════════════════════════════════════════════════════════════════════════
with tab4:
    B = BUDGET
    st.markdown(f"""
    <div class="sec-eyebrow">Onglet 04 · Chiffrage — recalculé depuis le Gantt courant</div>
    <h2 class="sec-title">Budget global · <em>{B['grand_total']:,} €</em></h2>
    <p class="sec-lede">
      Budget recalculé en temps réel depuis le plan Gantt courant. Toute modification
      de durée ou de responsable dans le Gantt se répercute immédiatement ici.
    </p>""".replace(",", " "), unsafe_allow_html=True)

    dt = B["grand_total"] - BUDGET_BASE["grand_total"]
    b1,b2,b3,b4 = st.columns(4)
    with b1:
        cls = "red" if dt>0 else ("grn" if dt<0 else "")
        st.markdown(f'<div class="kpi"><div class="kpi-label">Budget total</div><div class="kpi-value {cls}">{B["grand_total"]:,} €</div><div class="kpi-hint">{"+" if dt>0 else ""}{dt:,} € vs plan initial</div></div>'.replace(",", " "), unsafe_allow_html=True)
    with b2:
        pct = round(B["total_rh"]/B["grand_total"]*100)
        st.markdown(f'<div class="kpi"><div class="kpi-label">Ressources humaines</div><div class="kpi-value">{B["total_rh"]:,} €</div><div class="kpi-hint">{pct} % du total</div></div>'.replace(",", " "), unsafe_allow_html=True)
    with b3:
        st.markdown(f'<div class="kpi"><div class="kpi-label">Hors RH</div><div class="kpi-value">{B["total_autres"]:,} €</div><div class="kpi-hint">Infra · licences · tests · MKT</div></div>'.replace(",", " "), unsafe_allow_html=True)
    with b4:
        st.markdown(f'<div class="kpi"><div class="kpi-label">Réserve aléas 10 %</div><div class="kpi-value">{B["reserve"]:,} €</div></div>'.replace(",", " "), unsafe_allow_html=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    cg1,cg2 = st.columns([1,1.3])
    with cg1:
        df_cat = B["df"].groupby("Catégorie")["Montant (€)"].sum().reset_index().sort_values("Montant (€)",ascending=False)
        fig_d = go.Figure(go.Pie(labels=df_cat["Catégorie"],values=df_cat["Montant (€)"],hole=0.6,
                                  marker=dict(colors=["#1A1715","#C8541A","#2E5984","#3A6B3A","#7A2E5C","#8C3F11"],
                                              line=dict(color="#FAF6EE",width=2)),
                                  textinfo="label+percent",textfont=dict(family="Manrope",size=11,color="#1A1715")))
        fig_d.update_layout(height=400,showlegend=False,paper_bgcolor="#FAF6EE",margin=dict(t=20,l=10,r=10,b=10),
                             annotations=[dict(text=f"<b>{B['grand_total']:,} €</b>".replace(",", " "),
                                               x=0.5,y=0.5,font=dict(family="Fraunces",size=20,color="#1A1715"),showarrow=False)])
        st.plotly_chart(fig_d, use_container_width=True)
    with cg2:
        fig_tm = px.treemap(B["df"],path=["Catégorie","Poste"],values="Montant (€)",color="Catégorie",
                             color_discrete_map={"Ressources humaines":"#1A1715","Infrastructure":"#2E5984",
                                                 "Licences":"#7A2E5C","Tests & QA":"#3A6B3A",
                                                 "Marketing":"#8C3F11","Réserve":"#C8541A"})
        fig_tm.update_layout(height=400,paper_bgcolor="#FAF6EE",margin=dict(t=20,l=10,r=10,b=10),font=dict(family="Manrope",size=11))
        st.plotly_chart(fig_tm, use_container_width=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    df_bd = B["df"].copy()
    df_bd["% du total"] = (df_bd["Montant (€)"]/B["grand_total"]*100).round(1)
    st.dataframe(df_bd, use_container_width=True, hide_index=True, height=600,
                 column_config={"Montant (€)":st.column_config.NumberColumn(format="%d €"),
                                "TJM (€)":st.column_config.NumberColumn(format="%d €"),
                                "J/H":st.column_config.NumberColumn(format="%d"),
                                "% du total":st.column_config.ProgressColumn(format="%.1f %%",min_value=0,max_value=100)})

    tjh_cur = sum(t["jours"] for t in TASKS)
    st.markdown(f"""
    <div class="info-box" style="margin-top:1.5rem;">
      <strong>Synthèse</strong>
      <p>Budget courant : <strong>{B['grand_total']:,} €</strong> pour <strong>{tjh_cur} J/H</strong>
         sur <strong>{(PROJECT_END-PROJECT_START).days} jours calendaires</strong>.
         Coût moyen : <strong>{round(B['grand_total']/tjh_cur):,} €/J/H</strong>.
      </p>
    </div>""".replace(",", " "), unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# ONGLET 5 — DASHBOARD
# ═════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown("""
    <div class="sec-eyebrow">Onglet 05 · Pilotage</div>
    <h2 class="sec-title">Dashboard <em>dynamique</em> de suivi</h2>
    <p class="sec-lede">
      Suivi à 3 jalons clés cohérents avec le plan Gantt courant. Risques, impacts planning
      et impacts budget simulés pour chaque étape.
    </p>""", unsafe_allow_html=True)

    J1D = max(t["fin_offset"] for t in TASKS if t["phase"] in ("Cadrage","Maquettage"))
    J2D = max(t["fin_offset"] for t in TASKS if t["phase"] in ("Backend","Frontend"))
    J3D = END_OFFSET
    GT  = BUDGET["grand_total"]

    JALONS = {
        "Jalon 1 — Fin maquettage & cadrage": {
            "date":working_day_to_date(J1D),"avancement_pct":22,
            "budget_consomme":int(GT*0.20),"budget_prevu":int(GT*0.22),
            "jh_consommes":sum(t["jours"] for t in TASKS if t["phase"] in ("Cadrage","Maquettage")),
            "risques":[
                {"cat":"RH","niv":"med","titre":"Stagiaire QA en montée en compétences plus lente",
                 "desc":"Anaïs Lefèvre a besoin d'un accompagnement renforcé. Marc dégage 0,5j/sem de mentorat.",
                 "impact_jours":2,"impact_budget":1100},
                {"cat":"MOA","niv":"med","titre":"Validation tardive des maquettes par le CEO",
                 "desc":"2 allers-retours supplémentaires sur le tunnel scan. Décalage frontend +2 jours.",
                 "impact_jours":2,"impact_budget":1100},
                {"cat":"Technologie","niv":"low","titre":"Choix API Maps validé sans surcoût",
                 "desc":"Google Maps retenu vs Mapbox, intégration plus rapide, pas d'impact négatif.",
                 "impact_jours":0,"impact_budget":0},
            ],
        },
        "Jalon 2 — Fin développements (back + front)": {
            "date":working_day_to_date(J2D),"avancement_pct":78,
            "budget_consomme":int(GT*0.74),"budget_prevu":int(GT*0.72),
            "jh_consommes":sum(t["jours"] for t in TASKS if t["phase"] in ("Cadrage","Maquettage","Backend","Frontend")),
            "risques":[
                {"cat":"Technologie","niv":"high","titre":"Intégration Stripe 3DS2 complexifiée",
                 "desc":"Capture différée post remise main propre. +4 j backend (Julien Da Costa).",
                 "impact_jours":4,"impact_budget":2800},
                {"cat":"RH","niv":"med","titre":"Freelance designer indisponible 1 semaine",
                 "desc":"Sofia Renaud sur projet urgent parallèle. Tests UX décalés de 3 jours.",
                 "impact_jours":3,"impact_budget":1650},
                {"cat":"Technologie","niv":"med","titre":"Perf scan ISBN insuffisante sur Android bas de gamme",
                 "desc":"Switch vers ML Kit. +2 j Lead Dev.",
                 "impact_jours":2,"impact_budget":1240},
                {"cat":"MOA","niv":"low","titre":"Demande dashboard vendeur refusée",
                 "desc":"Repoussé en V1.1. Aucun impact sur le MVP.",
                 "impact_jours":0,"impact_budget":0},
            ],
        },
        "Jalon 3 — Mise en production": {
            "date":working_day_to_date(J3D),"avancement_pct":100,
            "budget_consomme":int(GT*1.04),"budget_prevu":int(GT*1.00),
            "jh_consommes":TOTAL_JH,
            "risques":[
                {"cat":"Technologie","niv":"high","titre":"Refus Apple App Store (guideline 3.1.5)",
                 "desc":"Reformulation CGV + ajustement UX. +3 j, +2 100 €.",
                 "impact_jours":3,"impact_budget":2100},
                {"cat":"MOA","niv":"med","titre":"Audit sécurité : 2 vulnérabilités mineures",
                 "desc":"Correctifs en 2 jours Lead Dev + Backend.",
                 "impact_jours":2,"impact_budget":1320},
                {"cat":"Budget","niv":"med","titre":"Dépassement absorbé par la réserve",
                 "desc":f"Surcoût total couvert par la réserve de 10 % ({BUDGET['reserve']:,} €).".replace(',', ' '),
                 "impact_jours":0,"impact_budget":0},
                {"cat":"Go-Live","niv":"low","titre":"Lancement effectif réussi",
                 "desc":"KPIs J+7 : 312 téléchargements, 87 livres déposés, 24 transactions à 1 €.",
                 "impact_jours":0,"impact_budget":0},
            ],
        },
    }

    sel_j = st.selectbox("Sélectionner un jalon", list(JALONS.keys()), index=1, key="selj")
    J = JALONS[sel_j]
    ijt = sum(r["impact_jours"] for r in J["risques"])
    ibt = sum(r["impact_budget"] for r in J["risques"])
    ecart_bgt = J["budget_consomme"] - J["budget_prevu"]
    ecart_pct = round(ecart_bgt/J["budget_prevu"]*100,1) if J["budget_prevu"] else 0

    st.markdown(f"""
    <div class="info-box">
      <strong>{sel_j}</strong>
      <p>Date : <strong>{J['date'].strftime('%d %B %Y')}</strong>
         &nbsp;·&nbsp; Avancement : <strong>{J['avancement_pct']} %</strong>
         &nbsp;·&nbsp; J/H consommés : <strong>{J['jh_consommes']} / {TOTAL_JH}</strong></p>
    </div>""", unsafe_allow_html=True)

    d1,d2,d3,d4 = st.columns(4)
    with d1: st.metric("Avancement", f"{J['avancement_pct']} %")
    with d2: st.metric("Budget consommé", f"{J['budget_consomme']:,} €".replace(",", " "),
                       f"{ecart_pct:+.1f} % vs prévu", delta_color="inverse")
    with d3: st.metric("J/H consommés", f"{J['jh_consommes']} / {TOTAL_JH}")
    with d4: st.metric("Risques actifs", f"{len(J['risques'])}",
                       f"+{ijt} j · +{ibt:,} €".replace(",", " "), delta_color="inverse")

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    g1,g2 = st.columns([1.2,1])
    with g1:
        cumul = [{"Jalon":n.split(" — ")[0],"Prévu":d["budget_prevu"],"Consommé":d["budget_consomme"],"sel":(n==sel_j)}
                 for n,d in JALONS.items()]
        df_cum = pd.DataFrame(cumul)
        fig_cum = go.Figure()
        fig_cum.add_trace(go.Bar(x=df_cum["Jalon"],y=df_cum["Prévu"],name="Prévu",marker=dict(color="#E8DFCE"),
                                  text=[f"{v:,} €".replace(",", " ") for v in df_cum["Prévu"]],textposition="outside",
                                  textfont=dict(family="JetBrains Mono",size=10,color="#4A4540")))
        fig_cum.add_trace(go.Bar(x=df_cum["Jalon"],y=df_cum["Consommé"],name="Consommé",
                                  marker=dict(color=["#C8541A" if s else "#1A1715" for s in df_cum["sel"]],
                                              line=dict(color="#1A1715",width=1)),
                                  text=[f"{v:,} €".replace(",", " ") for v in df_cum["Consommé"]],textposition="outside",
                                  textfont=dict(family="JetBrains Mono",size=10,color="#1A1715")))
        fig_cum.update_layout(barmode="group",height=380,paper_bgcolor="#FAF6EE",plot_bgcolor="#FFFCF5",
                              font=dict(family="Manrope",size=11,color="#1A1715"),margin=dict(t=10,l=10,r=10,b=10),
                              yaxis=dict(title="Budget (€)",gridcolor="#E8DFCE"),xaxis=dict(title=""),
                              legend=dict(orientation="h",yanchor="bottom",y=1.02,xanchor="left",x=0,bgcolor="rgba(0,0,0,0)"))
        st.plotly_chart(fig_cum, use_container_width=True)
    with g2:
        fig_jg = go.Figure(go.Indicator(
            mode="gauge+number",value=J["avancement_pct"],
            number={"suffix":" %","font":{"family":"Fraunces","size":42,"color":"#1A1715"}},
            gauge={"axis":{"range":[0,100],"tickfont":{"family":"JetBrains Mono","size":9,"color":"#8B847B"}},
                   "bar":{"color":"#C8541A","thickness":0.7},"bgcolor":"#FFFCF5",
                   "borderwidth":1,"bordercolor":"#E8DFCE",
                   "steps":[{"range":[0,33],"color":"#FFEEDD"},{"range":[33,66],"color":"#F4D9B8"},
                             {"range":[66,100],"color":"#E8C896"}]}
        ))
        fig_jg.update_layout(height=380,paper_bgcolor="#FAF6EE",margin=dict(t=20,l=20,r=20,b=20))
        st.plotly_chart(fig_jg, use_container_width=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    st.markdown('<div class="sec-eyebrow">Risques survenus à ce jalon</div>', unsafe_allow_html=True)

    def risk_html(r):
        return f"""<div class="risk {r['niv']}">
          <div class="risk-head"><div class="risk-title">{r['titre']}</div>
          <div class="risk-cat">{r['cat']}</div></div>
          <div class="risk-desc">{r['desc']}</div>
          <div class="risk-impact">Impact planning : <strong>+{r['impact_jours']} j</strong>
          &nbsp;·&nbsp; Impact budget : <strong>+{r['impact_budget']:,} €</strong></div>
        </div>""".replace(",", " ")

    rsk = J["risques"]
    half = math.ceil(len(rsk)/2)
    rc1,rc2 = st.columns(2)
    with rc1:
        for r in rsk[:half]: st.markdown(risk_html(r), unsafe_allow_html=True)
    with rc2:
        for r in rsk[half:]: st.markdown(risk_html(r), unsafe_allow_html=True)

    st.markdown('<hr class="div-rule">', unsafe_allow_html=True)
    s1,s2,s3 = st.columns(3)
    with s1: st.markdown(f'<div class="kpi"><div class="kpi-label">Impact planning cumulé</div><div class="kpi-value">+{ijt} j</div><div class="kpi-hint">vs planning initial</div></div>', unsafe_allow_html=True)
    with s2: st.markdown(f'<div class="kpi"><div class="kpi-label">Impact budget cumulé</div><div class="kpi-value">+{ibt:,} €</div><div class="kpi-hint">absorbé par la réserve</div></div>'.replace(",", " "), unsafe_allow_html=True)
    with s3:
        marge = BUDGET["reserve"] - ibt
        st.markdown(f'<div class="kpi"><div class="kpi-label">Réserve restante</div><div class="kpi-value">{marge:,} €</div><div class="kpi-hint">sur {BUDGET["reserve"]:,} € initiaux</div></div>'.replace(",", " "), unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<hr class="div-rule">
<div style="display:flex;justify-content:space-between;font-family:'JetBrains Mono',monospace;
            font-size:0.7rem;color:#8B847B;letter-spacing:0.1em;text-transform:uppercase;
            padding:1rem 0 2rem 0;">
  <div>Book One · Budget IT · Édition {PROJECT_START.year}</div>
  <div>Plan courant · {TOTAL_JH} J/H · {BUDGET['grand_total']:,} € · Livraison {PROJECT_END.strftime('%d.%m.%Y')}</div>
</div>
""".replace(",", " "), unsafe_allow_html=True)
