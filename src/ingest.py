import praw
import polars as pl
import json
from datetime import datetime, timezone
from typing import Dict, Any, List
from pathlib import Path
import logging
from tqdm import tqdm
import time
from dotenv import load_dotenv
import importlib
import src.config as config_module  # Importar el módulo explícitamente

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Recargar las variables de entorno
load_dotenv()

# Forzar recarga del módulo de configuración
importlib.reload(config_module)

# Crear una nueva instancia de configuración
config = config_module.Config()

# Validar configuración
config.validate_env()

class RedditIngestor:
    """Clase para ingestar datos desde Reddit API hacia la capa Bronze"""
    
    def __init__(self):
        # Inicializar cliente Reddit
        self.reddit = praw.Reddit(
            client_id=config.REDDIT_CLIENT_ID,
            client_secret=config.REDDIT_CLIENT_SECRET,
            user_agent=config.REDDIT_USER_AGENT
        )
        
        # Cargar esquema bronze
        with open(config.BRONZE_SCHEMA_PATH, 'r') as f:
            self.bronze_schema = json.load(f)
        
        self.bronze_fields = set(self.bronze_schema["properties"].keys())
        
    def extract_submission_data(self, submission) -> Dict[str, Any]:
        """Extrae y estructura datos de un submission de Reddit"""
        
        # Obtener datos raw
        submission_vars = vars(submission)
        raw_payload = {k: v for k, v in submission_vars.items() 
                      if isinstance(v, (str, int, float, bool, type(None)))}
        
        # Procesar campo 'edited' (puede ser bool o timestamp)
        edited_bool = False
        edited_utc = None
        if hasattr(submission, 'edited') and submission.edited:
            if isinstance(submission.edited, bool):
                edited_bool = submission.edited
            else:
                edited_bool = True
                edited_utc = float(submission.edited)
        
        # Timestamps
        ingest_ts = datetime.now(timezone.utc)
        created_ts = datetime.fromtimestamp(submission.created_utc, timezone.utc)
        
        # Datos core mapeados
        core_data = {
            "id": str(submission.id),
            "title": str(submission.title),
            "selftext": str(submission.selftext) if submission.selftext else "",
            "author": str(submission.author) if submission.author else None,
            "author_fullname": getattr(submission, 'author_fullname', None),
            "author_premium": getattr(submission, 'author_premium', False),
            "author_patreon_flair": getattr(submission, 'author_patreon_flair', False),
            "author_flair_text": getattr(submission, 'author_flair_text', None),
            "author_flair_css_class": getattr(submission, 'author_flair_css_class', None),
            "author_flair_type": getattr(submission, 'author_flair_type', None),
            "subreddit": str(submission.subreddit),
            "subreddit_id": str(submission.subreddit_id),
            "subreddit_name_prefixed": str(submission.subreddit_name_prefixed),
            "subreddit_type": getattr(submission, 'subreddit_type', None),
            "subreddit_subscribers": getattr(submission, 'subreddit_subscribers', 0),
            "created_utc": float(submission.created_utc),
            "created_ts": created_ts.isoformat(),
            "edited_bool": edited_bool,
            "edited_utc": edited_utc,
            "distinguished": getattr(submission, 'distinguished', None),
            "is_self": bool(submission.is_self),
            "over_18": bool(submission.over_18),
            "spoiler": bool(submission.spoiler),
            "locked": bool(submission.locked),
            "archived": bool(submission.archived),
            "quarantine": bool(getattr(submission, 'quarantine', False)),
            "stickied": bool(submission.stickied),
            "is_original_content": bool(getattr(submission, 'is_original_content', False)),
            "is_meta": bool(getattr(submission, 'is_meta', False)),
            "is_crosspostable": bool(getattr(submission, 'is_crosspostable', True)),
            "score": int(submission.score),
            "ups": int(submission.ups),
            "downs": int(getattr(submission, 'downs', 0)),
            "upvote_ratio": float(submission.upvote_ratio),
            "num_comments": int(submission.num_comments),
            "num_crossposts": int(getattr(submission, 'num_crossposts', 0)),
            "view_count": getattr(submission, 'view_count', None),
            "visited": bool(getattr(submission, 'visited', False)),
            "hide_score": bool(getattr(submission, 'hide_score', False)),
            "send_replies": bool(getattr(submission, 'send_replies', True)),
            "can_mod_post": bool(getattr(submission, 'can_mod_post', False)),
            "suggested_sort": getattr(submission, 'suggested_sort', None),
            "domain": str(submission.domain),
            "url": str(submission.url),
            "url_overridden_by_dest": getattr(submission, 'url_overridden_by_dest', None),
            "permalink": str(submission.permalink),
            "thumbnail": str(getattr(submission, 'thumbnail', '')),
            "thumbnail_height": getattr(submission, 'thumbnail_height', None),
            "thumbnail_width": getattr(submission, 'thumbnail_width', None),
            "post_hint": getattr(submission, 'post_hint', None),
            "is_video": bool(submission.is_video),
            "is_gallery": bool(getattr(submission, 'is_gallery', False)),
            "media_only": bool(getattr(submission, 'media_only', False)),
            "media": json.dumps(submission.media) if submission.media else None,
            "secure_media": json.dumps(getattr(submission, 'secure_media', None)) if getattr(submission, 'secure_media', None) else None,
            "media_embed": json.dumps(getattr(submission, 'media_embed', {})),
            "secure_media_embed": json.dumps(getattr(submission, 'secure_media_embed', {})),
            "preview": json.dumps(getattr(submission, 'preview', {})) if hasattr(submission, 'preview') else None,
            "gallery_data": json.dumps(getattr(submission, 'gallery_data', None)) if getattr(submission, 'gallery_data', None) else None,
            "media_metadata": json.dumps(getattr(submission, 'media_metadata', {})),
            "link_flair_text": getattr(submission, 'link_flair_text', None),
            "link_flair_css_class": getattr(submission, 'link_flair_css_class', None),
            "link_flair_type": getattr(submission, 'link_flair_type', None),
            "link_flair_richtext": json.dumps(getattr(submission, 'link_flair_richtext', [])),
            "author_flair_richtext": json.dumps(getattr(submission, 'author_flair_richtext', [])),
            "crosspost_parent": getattr(submission, 'crosspost_parent', None),
            "crosspost_parent_list": json.dumps(getattr(submission, 'crosspost_parent_list', [])),
            "parent_whitelist_status": getattr(submission, 'parent_whitelist_status', None),
            "whitelist_status": getattr(submission, 'whitelist_status', None),
            "wls": getattr(submission, 'wls', None),
            "pwls": getattr(submission, 'pwls', None),
            "content_categories": json.dumps(getattr(submission, 'content_categories', [])),
            "discussion_type": getattr(submission, 'discussion_type', None),
            "treatment_tags": json.dumps(getattr(submission, 'treatment_tags', [])),
            "is_robot_indexable": bool(getattr(submission, 'is_robot_indexable', True)),
            "author_is_blocked": bool(getattr(submission, 'author_is_blocked', False)),
            "awarders": json.dumps(getattr(submission, 'awarders', [])),
            "all_awardings": json.dumps(getattr(submission, 'all_awardings', [])),
            "total_awards_received": int(getattr(submission, 'total_awards_received', 0)),
            "gilded": int(submission.gilded),
            "gildings": json.dumps(getattr(submission, 'gildings', {})),
            "poll_data": json.dumps(getattr(submission, 'poll_data', None)) if getattr(submission, 'poll_data', None) else None,
            "_ingest_ts": ingest_ts.timestamp(),
            "_ingest_ts_ts": ingest_ts.isoformat(),
            "raw_payload": json.dumps(raw_payload)
        }
        
        # Campos extras (no mapeados)
        extras = {}
        for key, value in submission_vars.items():
            if key not in self.bronze_fields and isinstance(value, (str, int, float, bool)):
                extras[key] = str(value)
        
        core_data["extras"] = extras
        
        return core_data
    
    def ingest_microbatch(self) -> None:
        """Ejecuta un microbatch de ingesta desde Reddit"""
        
        logger.info(f"Iniciando microbatch para subreddits: {', '.join(config.SUBREDDITS)}")
        
        # Validar que los subreddits no estén vacíos
        if not config.SUBREDDITS:
            logger.error("No se encontraron subreddits configurados para la ingesta.")
            return
        
        all_submissions = []
        
        for subreddit_name in config.SUBREDDITS:
            try:
                logger.info(f"Procesando r/{subreddit_name}")
                
                subreddit = self.reddit.subreddit(subreddit_name)
                submissions = list(subreddit.new(limit=config.MICROBATCH_LIMIT))
                
                for submission in tqdm(submissions, desc=f"r/{subreddit_name}"):
                    try:
                        submission_data = self.extract_submission_data(submission)
                        all_submissions.append(submission_data)
                    except Exception as e:
                        logger.error(f"Error procesando submission {submission.id}: {e}")
                        continue
                        
            except Exception as e:
                logger.error(f"Error procesando subreddit {subreddit_name}: {e}")
                continue
        
        if all_submissions:
            self._save_to_parquet(all_submissions)
            logger.info(f"Microbatch completado: {len(all_submissions)} submissions guardados")
        else:
            logger.warning("No se obtuvieron submissions en este microbatch")
    
    def _save_to_parquet(self, submissions: List[Dict[str, Any]]) -> None:
        """Guarda submissions en formato Parquet"""

        try:
            # Crear DataFrame con inferencia de esquema extendida
            df = pl.DataFrame(submissions, infer_schema_length=1000)

            # Forzar tipos de columnas para evitar inconsistencias
            for column in df.columns:
                try:
                    if df[column].dtype == pl.Utf8:
                        df = df.with_columns(df[column].cast(pl.Utf8).alias(column))
                    elif df[column].dtype == pl.Int64:
                        df = df.with_columns(df[column].cast(pl.Int64).alias(column))
                    elif df[column].dtype == pl.Float64:
                        df = df.with_columns(df[column].cast(pl.Float64).alias(column))
                except Exception as e:
                    logger.warning(f"No se pudo forzar el tipo de la columna {column}: {e}")

            # Eliminar duplicados por ID
            df = df.unique("id")

            # Crear nombre de archivo con timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"bronze_{timestamp}.parquet"
            filepath = config.BRONZE_DIR / filename

            # Asegurar que el directorio existe
            config.BRONZE_DIR.mkdir(parents=True, exist_ok=True)

            # Guardar archivo
            df.write_parquet(filepath)

            logger.info(f"Guardado {len(df)} submissions en {filepath}")
        except Exception as e:
            logger.error(f"Error al guardar submissions en Parquet: {e}")
            for submission in submissions:
                logger.debug(f"Submission problemático: {submission}")

def main():
    """Función principal para ejecutar ingesta"""
    
    ingestor = RedditIngestor()
    
    # Ejecutar microbatch único o bucle continuo
    if config.MICROBATCH_INTERVAL_SEC > 0:
        logger.info(f"Iniciando ingesta continua cada {config.MICROBATCH_INTERVAL_SEC} segundos")
        while True:
            try:
                ingestor.ingest_microbatch()
                time.sleep(config.MICROBATCH_INTERVAL_SEC)
            except KeyboardInterrupt:
                logger.info("Ingesta detenida por usuario")
                break
            except Exception as e:
                logger.error(f"Error en ingesta: {e}")
                time.sleep(60)  # Esperar 1 minuto antes de reintentar
    else:
        # Ejecutar solo una vez
        ingestor.ingest_microbatch()

if __name__ == "__main__":
    main()
