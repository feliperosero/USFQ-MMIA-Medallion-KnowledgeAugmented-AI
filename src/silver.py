import polars as pl
import json
import re
from datetime import datetime
from pathlib import Path
import logging
from typing import Dict, Any
import datetime
from tqdm import tqdm

from .config import config

# Configurar logging para guardar en archivo
log_dir = Path(__file__).parent.parent / "logs"
log_dir.mkdir(parents=True, exist_ok=True)
log_file = log_dir / "silver.log"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class SilverTransformer:
    """Transforma datos de Bronze a Silver con limpieza y renombrado a español"""
    
    def __init__(self):
        # Cargar esquemas
        with open(config.BRONZE_SCHEMA_PATH, 'r') as f:
            self.bronze_schema = json.load(f)
        
        with open(config.SILVER_SCHEMA_PATH, 'r') as f:
            self.silver_schema = json.load(f)
        
        # Mapeo de columnas inglés -> español
        self.column_mapping = {
            "id": "id",
            "title": "titulo",
            "selftext": "texto",
            "author": "autor",
            "author_fullname": "autor_nombre_completo",
            "author_premium": "autor_premium",
            "author_patreon_flair": "autor_patreon",
            "author_flair_text": "autor_flair_texto",
            "author_flair_css_class": "autor_flair_css",
            "author_flair_type": "autor_flair_tipo",
            "subreddit": "subreddit_nombre",
            "subreddit_id": "subreddit_id",
            "subreddit_name_prefixed": "subreddit_prefijado",
            "subreddit_type": "subreddit_tipo",
            "subreddit_subscribers": "subreddit_suscriptores",
            "created_utc": "fecha_creacion_utc",
            "created_ts": "fecha_creacion",
            "edited_bool": "editado",
            "edited_utc": "editado_fecha",
            "distinguished": "distinguido",
            "is_self": "es_texto",
            "over_18": "es_adulto",
            "spoiler": "es_spoiler",
            "locked": "esta_bloqueado",
            "archived": "archivado",
            "quarantine": "en_cuarentena",
            "stickied": "esta_fijado",
            "is_original_content": "es_original",
            "is_meta": "es_meta",
            "is_crosspostable": "es_compartible",
            "score": "puntaje",
            "ups": "votos_positivos",
            "downs": "votos_negativos",
            "upvote_ratio": "ratio_upvotes",
            "num_comments": "total_comentarios",
            "num_crossposts": "total_republicaciones",
            "view_count": "vistas",
            "visited": "visitado",
            "hide_score": "ocultar_puntaje",
            "send_replies": "enviar_respuestas",
            "can_mod_post": "puede_mod",
            "suggested_sort": "orden_sugerido",
            "domain": "dominio",
            "url": "url",
            "url_overridden_by_dest": "url_destino",
            "permalink": "enlace_permanente",
            "thumbnail": "miniatura",
            "thumbnail_height": "miniatura_alto",
            "thumbnail_width": "miniatura_ancho",
            "post_hint": "pista_contenido",
            "is_video": "es_video",
            "is_gallery": "es_galeria",
            "media_only": "solo_media",
            "media": "media_json",
            "secure_media": "media_segura_json",
            "media_embed": "media_embed_json",
            "secure_media_embed": "media_segura_embed_json",
            "preview": "previsualizacion_json",
            "gallery_data": "datos_galeria_json",
            "media_metadata": "metadatos_media_json",
            "link_flair_text": "flair_texto",
            "link_flair_css_class": "flair_css",
            "link_flair_type": "flair_tipo",
            "link_flair_richtext": "flair_richtext_json",
            "author_flair_richtext": "autor_flair_richtext_json",
            "crosspost_parent": "padre_republicacion",
            "crosspost_parent_list": "lista_republicaciones_json",
            "parent_whitelist_status": "estado_lista_blanca_padre",
            "whitelist_status": "estado_lista_blanca",
            "wls": "wls",
            "pwls": "pwls",
            "content_categories": "categorias_contenido_json",
            "discussion_type": "tipo_discusion",
            "treatment_tags": "etiquetas_tratamiento_json",
            "is_robot_indexable": "indexable_por_robot",
            "author_is_blocked": "autor_bloqueado",
            "awarders": "premiadores_json",
            "all_awardings": "premiaciones_json",
            "total_awards_received": "total_premios",
            "gilded": "gilded",
            "gildings": "gildings_json",
            "poll_data": "datos_encuesta_json"
        }
    
    def clean_text(self, text: str) -> str:
        """Limpia texto básico"""
        if not text or text.strip() == "":
            return ""
        
        # Convertir a lowercase
        text = text.lower()
        
        # Remover URLs simples
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remover mentions simples
        text = re.sub(r'@\w+', '', text)
        text = re.sub(r'/u/\w+', '', text)
        text = re.sub(r'u/\w+', '', text)
        
        # Limpiar espacios múltiples
        text = re.sub(r'\\s+', ' ', text)
        
        return text.strip()
    
    def _handle_inconsistent_types(self, dfs: list[pl.DataFrame]) -> tuple[list[pl.DataFrame], dict]:
        """Maneja tipos inconsistentes en columnas y retorna DataFrames ajustados."""
        all_columns = set(col for df in dfs for col in df.columns)
        column_types = {}

        for col in all_columns:
            types = set(df[col].dtype for df in dfs if col in df.columns)
            if len(types) > 1:
                logger.warning(f"Columna '{col}' tiene tipos inconsistentes: {types}. Forzando a Utf8.")
                column_types[col] = pl.Utf8
            else:
                column_types[col] = types.pop()

        for i, df in enumerate(dfs):
            for col, dtype in column_types.items():
                if col in df.columns:
                    try:
                        if dtype == pl.Float64:
                            df = df.with_columns(
                                pl.col(col)
                                .str.replace_all(r"[^0-9.]", "")
                                .fill_null("0")
                                .cast(pl.Float64)
                                .fill_null(0.0)
                            )
                        else:
                            df = df.with_columns(pl.col(col).cast(dtype))
                    except Exception as e:
                        logger.error(f"Error forzando tipo en columna '{col}' del archivo {i}: {e}")
            dfs[i] = df

        return dfs, column_types

    def transform_bronze_to_silver(self) -> None:
        """Transforma todos los archivos Bronze a Silver"""
        
        logger.info("Iniciando transformación Bronze -> Silver")
        
        # Leer todos los archivos Parquet de Bronze
        bronze_files = list(config.BRONZE_DIR.glob("*.parquet"))
        
        if not bronze_files:
            logger.warning("No se encontraron archivos Bronze para procesar")
            return
        
        # Leer y combinar todos los archivos con barra de progreso
        dfs = []
        for file in tqdm(bronze_files, desc="Procesando archivos Bronze"):
            try:
                df = pl.read_parquet(file)
                dfs.append(df)
                logger.info(f"Leído {len(df)} registros de {file.name}")
            except Exception as e:
                logger.error(f"Error leyendo {file}: {e}")
                continue
        
        if not dfs:
            logger.error("No se pudieron leer archivos Bronze")
            return
        
        dfs, column_types = self._handle_inconsistent_types(dfs)
        
        # Registrar tipos de columnas antes de concatenar
        for i, df in enumerate(dfs):
            logger.info(f"Tipos de columnas en archivo {i}: {df.schema}")
        
        # Eliminar la columna 'extras' antes de concatenar
        dfs = [df.drop('extras') if 'extras' in df.columns else df for df in dfs]
        
        # Combinar todos los DataFrames
        combined_df = pl.concat(dfs)
        
        # Eliminar duplicados por ID
        combined_df = combined_df.unique("id")
        
        # Cambiar el nombre de la columna a 'subreddit' en lugar de 'subreddit_nombre'
        subreddit_duplicates = combined_df.group_by("subreddit").agg(
            pl.col("id").count().alias("duplicados")
        )

        # Validar rango de fechas en los datos
        min_date = combined_df.select(pl.col("created_utc").min()).to_numpy()[0][0]
        max_date = combined_df.select(pl.col("created_utc").max()).to_numpy()[0][0]

        # Forzar tipos consistentes para todas las columnas
        for col in combined_df.columns:
            if combined_df[col].dtype == pl.Null:
                combined_df = combined_df.with_columns(pl.col(col).fill_null("N/A").cast(pl.Utf8))
            elif combined_df[col].dtype == pl.Float64:
                combined_df = combined_df.with_columns(pl.col(col).cast(pl.Float64))
            elif combined_df[col].dtype == pl.Int64:
                combined_df = combined_df.with_columns(pl.col(col).cast(pl.Int64))
            elif combined_df[col].dtype == pl.Boolean:
                combined_df = combined_df.with_columns(pl.col(col).cast(pl.Boolean))
            elif combined_df[col].dtype == pl.Utf8:
                combined_df = combined_df.with_columns(pl.col(col).cast(pl.Utf8))
        
        # Validar columnas problemáticas y asignar valores por defecto según su tipo
        for col in combined_df.columns:
            try:
                # Intentar concatenar la columna para validar consistencia
                _ = pl.concat([pl.DataFrame({col: df[col]}) for df in dfs])
            except pl.exceptions.SchemaError as e:
                logger.error(f"Error en la columna '{col}': {e}")
                # Detectar el tipo de dato y asignar un valor por defecto
                dtype = combined_df[col].dtype
                if dtype == pl.Utf8:
                    default_value = "NA"
                elif dtype == pl.Int64:
                    default_value = 0
                elif dtype == pl.Float64:
                    default_value = 0.0
                elif dtype == pl.Boolean:
                    default_value = False
                else:
                    default_value = None

                # Reemplazar valores Null con el valor por defecto
                combined_df = combined_df.with_columns(pl.col(col).fill_null(default_value))
        
        # Registrar columnas disponibles en combined_df para depuración
        logger.info(f"Columnas disponibles en combined_df: {combined_df.columns}")
        
        # Aplicar transformaciones
        transformed_df = self._apply_transformations(combined_df)
        
        # Guardar resultado
        self._save_silver_data(transformed_df)
        
        # Consolidar resumen final
        logger.info("\nResumen del proceso:")
        logger.info(f"Total de registros combinados: {len(combined_df)}")
        logger.info(f"Registros únicos después de deduplicación: {len(combined_df.unique('id'))}")
        logger.info(f"Rango de fechas en los datos: {datetime.datetime.fromtimestamp(min_date, datetime.timezone.utc)} - {datetime.datetime.fromtimestamp(max_date, datetime.timezone.utc)}")
        logger.info(f"Archivos procesados: {len(bronze_files)}")
        logger.info("Métricas básicas relevantes:")
        logger.info(subreddit_duplicates)
        
        logger.info("Transformación Bronze -> Silver completada")
    
    def _cast_null_columns(self, df: pl.DataFrame) -> pl.DataFrame:
        """Convierte columnas con valores Null a tipos predeterminados"""
        for column in df.columns:
            if df[column].dtype == pl.Null:
                df = df.with_columns(pl.col(column).cast(pl.Utf8))
        return df

    def _apply_transformations(self, df: pl.DataFrame) -> pl.DataFrame:
        """Aplica todas las transformaciones de limpieza y renombrado"""
        
        # Convertir columnas con valores Null a tipos predeterminados
        df = self._cast_null_columns(df)
        
        # Aplicar limpieza de texto
        df = df.with_columns([
            pl.col("title").map_elements(self.clean_text, return_dtype=pl.String).alias("titulo_limpio"),
            pl.col("selftext").map_elements(self.clean_text, return_dtype=pl.String).alias("texto_limpio")
        ])
        
        # Convertir timestamps a datetime
        df = df.with_columns([
            pl.from_epoch(pl.col("created_utc"), time_unit="s").alias("fecha_creacion_dt")
        ])
        
        # Renombrar columnas según mapeo
        rename_dict = {}
        for old_col, new_col in self.column_mapping.items():
            if old_col in df.columns:
                rename_dict[old_col] = new_col
        
        df = df.rename(rename_dict)
        
        # Agregar columnas de fecha_creacion en formato datetime
        if "fecha_creacion_dt" in df.columns:
            df = df.drop("fecha_creacion_dt")
        
        # Usar created_ts que ya viene en formato ISO
        if "created_ts" in df.columns:
            df = df.with_columns([
                pl.col("created_ts").str.to_datetime().alias("fecha_creacion")
            ])
        
        # Eliminar columnas complejas si no son necesarias
        columns_to_drop = ["extras"]
        # Verificar si la columna 'extras' existe antes de eliminarla
        columns_to_drop = [col for col in columns_to_drop if col in df.columns]
        df = df.drop(columns_to_drop)

        # Manejar columnas con valores Null reemplazándolos por 'NA'
        columns_with_nulls = [
            "edited_utc", "distinguished", "view_count", "gallery_data",
            "crosspost_parent", "parent_whitelist_status", "whitelist_status",
            "poll_data", "discussion_type"
        ]

        for col in columns_with_nulls:
            if col in df.columns:
                df = df.with_columns(pl.col(col).fill_null("NA").cast(pl.Utf8))

        # Eliminar la columna 'extras' si existe
        if "extras" in df.columns:
            df = df.drop("extras")
        
        return df
    
    def _save_silver_data(self, df: pl.DataFrame) -> None:
        """Guarda datos transformados en capa Silver"""
        
        # Asegurar que el directorio existe
        config.SILVER_DIR.mkdir(parents=True, exist_ok=True)
        
        # Guardar archivo (overwrite)
        filepath = config.SILVER_DIR / "silver.parquet"
        df.write_parquet(filepath)
        
        logger.info(f"Guardados {len(df)} registros en {filepath}")

def main():
    """Función principal para ejecutar transformación Silver"""
    
    transformer = SilverTransformer()
    transformer.transform_bronze_to_silver()

if __name__ == "__main__":
    main()
