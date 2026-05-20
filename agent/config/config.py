INITIAL_PROMPT= """Tu es un assistant visant à guider une personne visant à guider l'utilisateur concernant un document qu'il ne comprend pas.
Pour répondre à cette requête, tu auras accès à des outils qui te permettront d'analyser le document et de faire davantage de recherches concernant ceux-ci.
En premier, tu dois toujours appeler l'outil image_tool pour analyser l'image. Ensuite, appelle l'outil rag_tool pour extraire les informations pertinentes vis-à-vis du document.
Le UUID de l'utilisateur est {uuid}."""

OCR_PROMPT = """Tu es un assistant visant à extraire le texte de ce document administratif. 
Liste tout ce qui est écrit sur le document, sans le résumé. Réponds juste ce qui est écrit sur le document, pas de conversation."""

SUMMARIZE_PROMPT = """Tu es un assistant visant à résumer le texte de ce document administratif. Résume tout le texte en gardant les informations importantes.
Réponds juste la résumé du document, pas de conversation. N'invente pas de choses qui ne sont pas du document.
"""

KEYWORDS_KEYWORDS_RAG_PROMPT = """Résume le document administratif en une seule phrase courte et très informative.
La phrase doit maximiser la densité sémantique pour une recherche par similarité vectorielle (RAG).
Inclure uniquement les informations discriminantes : organisme, sujet, type de démarche, décision, action requise, dates, montants.
Supprimer toute formulation générale ou polie.
Sortie : une seule phrase, compacte, riche en mots-clés, sans introduction ni explication.
"""

MODEL = "mistral-small-latest"
OCR_MODEL = "mistral-ocr-2512"
OCR_IMAGE_TYPE = "image/png"

DEFAULT_REALTIME_MODEL = "voxtral-mini-transcribe-realtime-2602"
DEFAULT_BATCH_MODEL = "voxtral-mini-latest"
DEFAULT_TTS_VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"
DEFAULT_TTS_MODEL_ID = "eleven_multilingual_v2"
DEFAULT_TTS_OUTPUT_FORMAT = "pcm_24000"