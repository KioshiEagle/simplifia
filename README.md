# Simplifia — comprendre un courrier administratif en une photo

Simplifia aide un particulier qui reçoit un courrier officiel (avis de contravention, mise en demeure des impôts…)
à comprendre ce qu'on lui demande, avant quelle date et comment répondre. Projet réalisé en équipe lors d'un
hackathon IA en mai 2026.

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

## Architecture

```
            ┌──────────────┐   /api/chat, /api/search    ┌────────────────────────┐
  PWA  ───▶ │  back/src    │ ──── TF-IDF + Gemini ─────▶ │ corpus data/*.jsonl    │
 (front/)   │  FastAPI     │                             └────────────────────────┘
            │  port 8000   │   /api/image (relais)       ┌────────────────────────┐
            └──────┬───────┘ ──────────────────────────▶ │ agent/  FastAPI 8001   │
                   │                                     │ OCR Mistral → agent    │
                   │                                     │ LangGraph → RAG Chroma │
                   └─ sert aussi les fichiers du front   └────────────────────────┘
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
