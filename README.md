# Simplifia — comprendre un courrier administratif en une photo

Simplifia aide un particulier qui reçoit un courrier officiel (avis de contravention, mise en demeure des impôts…)
à comprendre ce qu'on lui demande, avant quelle date et comment répondre. Projet réalisé en équipe lors d'un
hackathon IA en mai 2026.

![Python 3.13](https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?logo=langchain&logoColor=white)
![PWA](https://img.shields.io/badge/PWA-5A0FC8?logo=pwa&logoColor=white)
![Licence MIT](https://img.shields.io/badge/licence-MIT-green)
![Statut : archivé](https://img.shields.io/badge/statut-archiv%C3%A9-lightgrey)

> Prototype réalisé pendant un hackathon : **ce n'est pas un service officiel de l'État**. L'identité visuelle
> reprend celle des sites publics pour les besoins de la maquette.

## Le problème
Les courriers de l'administration sont rédigés dans un jargon dense : délais, voies de recours et démarches à
suivre sont difficiles à repérer, surtout pour les personnes peu à l'aise avec le français administratif.

## Ce que fait l'application
- L'usager **photographie** son courrier ou **colle son texte**.
- L'application résume le problème, la solution, le **délai à respecter** et les prochaines étapes.
- Elle propose un **modèle de réponse** à copier et indique où se rendre.
- Interface en français, anglais, espagnol et arabe, installable comme application (PWA).

Les réponses s'appuient sur une base de connaissances construite à partir des sites publics de l'ANTAI,
d'impots.gouv.fr et de service-public.fr, et citent les pages officielles.

## Aperçu

Parcours sur mobile. Les écrans de résultat montrent ici le contenu de démonstration de la maquette ; avec le
service `agent/` lancé, ils affichent l'analyse du courrier photographié.

| Accueil | Analyse | Résumé | Modèle de réponse |
|:---:|:---:|:---:|:---:|
| <img src="docs/img/accueil.png" width="200" alt="Écran d'accueil : prendre en photo ou coller un texte"> | <img src="docs/img/analyse.png" width="200" alt="Écran d'analyse en cours"> | <img src="docs/img/resume.png" width="200" alt="Résumé : le problème et la solution"> | <img src="docs/img/reponse.png" width="200" alt="Modèle de réponse à copier"> |

<table>
<tr>
<td width="50%" align="center">
<img src="data/exemples/mise_demeure_photo.png" width="300" alt="Photo d'un courrier fictif de mise en demeure"><br>
<sub>Exemple de courrier en entrée (fictif, jargon volontairement dense)</sub>
</td>
<td width="50%" align="center">
<img src="docs/img/accueil_ar.png" width="200" alt="Écran d'accueil en arabe, mise en page de droite à gauche"><br>
<sub>Interface en arabe, mise en page de droite à gauche</sub>
</td>
</tr>
</table>

## Architecture

```mermaid
flowchart LR
    U([Usager]) --> PWA["PWA<br/>front/"]
    PWA -->|"/api/chat"| API["API principale<br/>back/src · FastAPI :8000"]
    API --> TFIDF[("Index TF-IDF<br/>data/*.jsonl")]
    API -.->|"facultatif"| GEM["Gemini 2.5 Flash"]
    PWA -->|"/api/image"| API
    API -->|"relais"| AG["Service agent<br/>agent/ · FastAPI :8001"]
    AG --> OCR["OCR Mistral"]
    AG --> LG["Agent LangGraph<br/>Mistral Small"]
    LG --> CH[("ChromaDB<br/>embeddings OpenAI")]
    ETL["etl/<br/>scraping + conversion"] --> TFIDF
    ETL --> CH
```

```
etl/        scraping (Playwright, BeautifulSoup) et conversion XML → JSONL / Markdown pour le RAG
data/       corpus produits par l'ETL (ANTAI, impôts, fiches service-public « mises en demeure »)
data/exemples/  courriers fictifs pour tester l'application
back/src/   API principale : recherche TF-IDF en mémoire, génération avec Gemini 2.5 Flash, relais vers l'agent
agent/      service d'analyse de photo : OCR Mistral, agent LangGraph, recherche vectorielle ChromaDB
front/      PWA en HTML / CSS / JavaScript natif, servie par l'API principale
```

Le chat fonctionne sans aucune clé : l'API renvoie alors le document le plus pertinent, ses délais et ses liens
officiels, sans génération. L'analyse de photo nécessite le service `agent/` et ses clés Mistral et OpenAI.

## Installation

Python 3.13 et [uv](https://docs.astral.sh/uv/).

```bash
uv sync --extra agent                    # sans --extra agent : API principale et ETL seulement
uv run playwright install chromium       # seulement pour relancer le scraping
cp .env.example .env                     # puis renseigner les clés souhaitées
```

## Utilisation

1. Construire l'index vectoriel de l'agent (une fois, utilise les embeddings OpenAI) :

   ```bash
   uv run --extra agent python -m agent.index_data.indexing
   ```

2. Lancer le service d'analyse de photo :

   ```bash
   uv run --extra agent uvicorn agent.routes:app --port 8001
   ```

3. Lancer l'API principale et le front, dans un autre terminal :

   ```bash
   cd back/src
   uv run uvicorn main:app --port 8000
   ```

Puis ouvrir http://localhost:8000 (documentation de l'API sur `/docs`).

Exemple d'appel au chat :

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "J ai reçu une mise en demeure, quel est le délai ?", "domain": "impots"}'
```

Tester l'agent seul sur le courrier fictif : `uv run --extra agent python -m agent.demo_ocr`.

Régénérer les corpus (exemple ANTAI) :

```bash
uv run python etl/antai/scrape_antai.py --output data/antai/antai_knowledge_base.json
uv run python etl/antai/prepare_rag_corpus.py --input data/antai/antai_knowledge_base.json \
  --output data/antai/antai_rag_corpus.jsonl
```

`prepare_rag_corpus.py` propose aussi `--profile vector-db` et `--profile markdown`.

## Variables d'environnement

| Variable | Service | Rôle |
|---|---|---|
| `GEMINI_API_KEY` | API principale | Génération des réponses du chat (facultative) |
| `IMAGE_ANALYSIS_UPSTREAM_URL` | API principale | Adresse de l'agent, `http://localhost:8001/image` par défaut |
| `MISTRAL_API_KEY` | agent | OCR et modèle de l'agent (obligatoire) |
| `OPENAI_API_KEY` | agent | Embeddings de l'index ChromaDB (obligatoire) |

## Limites
Prototype de hackathon, pas une application de production :
- la photo du courrier est envoyée à l'API Mistral pour l'OCR ; ne pas l'utiliser avec de vrais documents
  sans en informer l'usager ;
- CORS ouvert à toutes les origines, aucune authentification ;
- la clé Gemini saisie dans l'interface est stockée dans le navigateur et transmise au backend ;
- le chat utilise un TF-IDF simple ; seule l'analyse de photo passe par la base vectorielle ;
- les réponses ne remplacent pas un conseil juridique.

Les courriers de `data/exemples/` sont **fictifs** (personne, adresse et références inventées) et ne
proviennent pas de l'administration.

## Équipe
- Aurélien Duvet : ETL et corpus, refonte du front, traductions, intégration de l'analyse de photo
- Théo Audurier et Ibrahim Bué : service d'analyse de photo (agent LangGraph, OCR, indexation et RAG ChromaDB)
- Jean-Charles Vente : interface PWA, première version de l'API et coordination

## Statut
Archivé : projet de hackathon, non maintenu.

## Licence
Code sous licence MIT (voir [LICENSE](LICENSE)). Les contenus de `data/` proviennent de sites publics de
l'administration française et restent soumis à leurs conditions de réutilisation.
