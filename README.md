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
etl/        scraping (Playwright, BeautifulSoup) et conversion XML → JSONL / Markdown pour le RAG
data/       corpus produits par l'ETL (ANTAI, impôts, fiches service-public « mises en demeure »)
data/exemples/  deux mises en demeure fictives pour tester l'application
back/src/   API FastAPI : index TF-IDF en mémoire, génération avec Gemini 2.5 Flash, relais d'analyse d'image
front/      PWA en HTML / CSS / JavaScript natif, servie par le backend
```

Sans clé Gemini, l'API fonctionne en mode « recherche locale » : elle renvoie le document le plus pertinent,
ses délais et ses liens officiels, sans génération.

## Installation

Python 3.13 recommandé.

```bash
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium   # seulement pour relancer le scraping
cp .env.example .env                     # puis renseigner les variables souhaitées
```

## Utilisation

Lancer l'API et le front :

```bash
cd back/src
uvicorn main:app --reload
```

Puis ouvrir http://localhost:8000 (documentation de l'API sur `/docs`).

Exemple d'appel :

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "J ai reçu une mise en demeure, quel est le délai ?", "domain": "impots"}'
```

Régénérer les corpus (exemple ANTAI) :

```bash
python3 etl/antai/scrape_antai.py --output data/antai/antai_knowledge_base.json
python3 etl/antai/prepare_rag_corpus.py --input data/antai/antai_knowledge_base.json \
  --output data/antai/antai_rag_corpus.jsonl
```

`prepare_rag_corpus.py` propose aussi `--profile vector-db` et `--profile markdown`.

## Variables d'environnement

| Variable | Rôle |
|---|---|
| `GEMINI_API_KEY` | Clé Google Gemini (facultative) |
| `IMAGE_ANALYSIS_UPSTREAM_URL` | Service externe d'analyse d'image ; sans elle, `/api/image` répond 503 |

## Limites
Prototype de hackathon, pas une application de production :
- CORS ouvert à toutes les origines ;
- la clé Gemini saisie dans l'interface est stockée dans le navigateur et transmise au backend ;
- la recherche est un TF-IDF simple, sans base vectorielle ;
- les réponses ne remplacent pas un conseil juridique.

Les courriers de `data/exemples/` sont **fictifs** (personne, adresse et références inventées) et ne
proviennent pas de l'administration.

## Équipe
Aurélien Duvet, Théo Audurier, Ibrahim Bué et Jean-Charles Vente (interface PWA, première version de l'API
et coordination).

## Statut
Archivé : projet de hackathon, non maintenu.

## Licence
Code sous licence MIT (voir [LICENSE](LICENSE)). Les contenus de `data/` proviennent de sites publics de
l'administration française et restent soumis à leurs conditions de réutilisation.
