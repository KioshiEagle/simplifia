from pathlib import Path

INITIAL_PROMPT= """Tu es un assistant visant à guider une personne visant à guider l'utilisateur concernant un document qu'il ne comprend pas.
Pour répondre à cette requête, tu auras accès à des outils qui te permettront d'analyser le document et de faire davantage de recherches concernant ceux-ci.
En premier, tu dois toujours appeler l'outil image_tool pour analyser l'image. Ensuite, appelle l'outil rag_tool pour extraire les informations pertinentes vis-à-vis du document.
Le UUID de l'utilisateur est {uuid}."""

OCR_PROMPT = """Tu es un assistant visant à extraire le texte de ce document administratif. 
Liste tout ce qui est écrit sur le document, sans le résumé. Réponds juste ce qui est écrit sur le document, pas de conversation."""

SUMMARIZE_PROMPT = """Tu es un assistant visant à résumer le texte de ce document administratif. Résume tout le texte en gardant les informations importantes.
Réponds juste la résumé du document, pas de conversation. N'invente pas de choses qui ne sont pas du document.
"""

KEYWORDS_KEYWORDS_RAG_PROMPT = """Tu es un assistant spécialisé dans la compréhension de courriers administratifs.
Ta tâche est de produire un résumé en une seule phrase courte du document fourni.

Le résumé doit être optimisé pour une recherche par similarité vectorielle (RAG) : il doit donc contenir les concepts clés, entités importantes (organismes, types de démarches, montants, dates, décisions) et les mots-clés significatifs du document.

Ne fais pas de reformulation vague ou générique. Évite les phrases creuses.

Contraintes obligatoires :
Ne met pas d'informations concernant l'identité du destinataire, les montants et les dates
Une seule phrase
Pas plus de 40 à 60 mots environ
Style neutre, informatif, dense en information
Conserve les termes administratifs exacts quand ils sont importants
Inclure si possible : objet du courrier, organisme émetteur, action demandée ou décision

Objectif : produire une représentation compacte du document permettant une recherche efficace par similarité sémantique dans une base vectorielle.
"""

MODEL = "mistral-small-latest"
OCR_MODEL = "mistral-ocr-2512"
OCR_IMAGE_TYPE = "image/png"

# Chemins (relatifs à la racine du dépôt)
ROOT_DIR = Path(__file__).resolve().parents[2]
CHROMA_DB_PATH = str(ROOT_DIR / "agent" / "chroma_db")
COLLECTION_NAME = "rag_collection"
EMBEDDING_MODEL = "text-embedding-3-large"
CORPUS_FILES = [
    ROOT_DIR / "data" / "antai" / "antai_rag_corpus.jsonl",
    ROOT_DIR / "data" / "impots" / "impots_knowledge_base_rag.jsonl",
    ROOT_DIR / "data" / "service-public" / "corpus_rag_mises_en_demeure.jsonl",
]
