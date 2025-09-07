#!/usr/bin/env python3
"""
Análisis de datos Bronze/Silver con Polars
Calcula métricas, duplicados y distribuciones por subreddit
"""

import polars as pl
from pathlib import Path
import logging
from typing import Dict, List, Tuple
import pyarrow as pa
from tqdm import tqdm
import time

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def find_parquet_files(base_path: Path, skip_legacy: bool = True) -> List[Path]:
    """
    Encuentra todos los archivos .parquet en un directorio y subdirectorios
    
    Args:
        base_path: Ruta base donde buscar archivos parquet
        skip_legacy: Si True, omite archivos directamente en bronze (versión legacy)
        
    Returns:
        Lista de rutas a archivos parquet
    """
    parquet_files = []
    if not base_path.exists() or not base_path.is_dir():
        logger.warning(f"Directorio no encontrado: {base_path}")
        return parquet_files
    
    # Para Bronze, buscar solo en subcarpetas por subreddit (nueva estructura)
    if base_path.name == "bronze" and skip_legacy:
        logger.info(f"Buscando archivos en subcarpetas de subreddit en {base_path}")
        # Buscar en subdirectorios (estructura por subreddit)
        for subdir in base_path.iterdir():
            if subdir.is_dir() and subdir.name != "legacy":
                sub_parquets = list(subdir.rglob("*.parquet"))
                parquet_files.extend(sub_parquets)
                logger.info(f"  - {subdir.name}: {len(sub_parquets)} archivos")
    else:
        # Para Silver o búsqueda normal
        parquet_files = list(base_path.rglob("*.parquet"))
    
    logger.info(f"Total encontrados {len(parquet_files)} archivos parquet en {base_path}")
    return parquet_files

def analyze_layer_data(parquet_files: List[Path], layer_name: str) -> Tuple[pl.DataFrame, Dict]:
    """
    Analiza datos de una capa (Bronze/Silver)
    
    Args:
        parquet_files: Lista de archivos parquet
        layer_name: Nombre de la capa (Bronze/Silver)
    
    Returns:
        Tuple con DataFrame consolidado y diccionario de métricas
    """
    logger.info(f"Analizando capa {layer_name}...")
    
    if not parquet_files:
        logger.warning(f"No se encontraron archivos parquet en {layer_name}")
        return pl.DataFrame(), {}
    
    # Leer todos los parquet y concatenar con barra de progreso
    dfs = []
    total_files = len(parquet_files)
    successful_reads = 0
    failed_reads = 0
    
    print(f"\n📂 Leyendo {total_files} archivos de {layer_name}...")
    
    # Usar tqdm para barra de progreso
    for file_path in tqdm(parquet_files, desc=f"Procesando {layer_name}", unit="archivo"):
        try:
            # Verificar tamaño del archivo para evitar archivos problemáticos
            file_size = file_path.stat().st_size
            if file_size == 0:
                logger.warning(f"Archivo vacío omitido: {file_path}")
                failed_reads += 1
                continue
                
            # Leer con timeout implícito y manejo de errores
            df = pl.read_parquet(file_path)
            
            if df.shape[0] > 0:  # Solo agregar si tiene datos
                dfs.append(df)
                successful_reads += 1
            else:
                logger.warning(f"Archivo sin datos omitido: {file_path.name}")
                
        except Exception as e:
            logger.error(f"Error leyendo {file_path.name}: {e}")
            failed_reads += 1
            continue
    
    logger.info(f"Lectura completada: {successful_reads} exitosos, {failed_reads} fallidos")
    
    if not dfs:
        logger.error(f"No se pudieron leer archivos válidos de {layer_name}")
        return pl.DataFrame(), {}
    
    # Concatenar todos los DataFrames con manejo de esquemas diferentes
    print(f"🔄 Consolidando {len(dfs)} DataFrames...")
    try:
        consolidated_df = pl.concat(dfs, how="vertical_relaxed")
        logger.info(f"Datos consolidados de {layer_name}: {consolidated_df.shape[0]:,} filas x {consolidated_df.shape[1]} columnas")
    except Exception as e:
        logger.error(f"Error concatenando datos de {layer_name}: {e}")
        return pl.DataFrame(), {}
    
    # Calcular métricas básicas
    metrics = {
        'total_records': consolidated_df.shape[0],
        'total_columns': consolidated_df.shape[1],
        'total_files': total_files,
        'successful_files': successful_reads,
        'failed_files': failed_reads,
        'columns': consolidated_df.columns
    }
    
    return consolidated_df, metrics

def analyze_subreddit_distribution(df: pl.DataFrame, layer_name: str) -> pl.DataFrame:
    """
    Analiza la distribución por subreddit
    
    Args:
        df: DataFrame con los datos
        layer_name: Nombre de la capa
        
    Returns:
        DataFrame con distribución por subreddit
    """
    logger.info(f"Analizando distribución por subreddit en {layer_name}")
    
    # Detectar columna de subreddit (puede ser 'subreddit' en Bronze o 'subreddit_nombre' en Silver)
    subreddit_col = None
    possible_cols = ['subreddit', 'subreddit_nombre', 'subreddit_name']
    
    for col in possible_cols:
        if col in df.columns:
            subreddit_col = col
            break
    
    if not subreddit_col:
        logger.warning(f"No se encontró columna de subreddit en {layer_name}")
        return pl.DataFrame()
    
    # Calcular distribución
    distribution = (
        df.group_by(subreddit_col)
        .agg([
            pl.count().alias('total_posts'),
            pl.col('id').n_unique().alias('unique_ids') if 'id' in df.columns else pl.lit(0).alias('unique_ids')
        ])
        .sort('total_posts', descending=True)
        .with_columns([
            pl.col('total_posts').cast(pl.Int64),
            (pl.col('total_posts') / pl.col('total_posts').sum() * 100).round(2).alias('percentage')
        ])
    )
    
    return distribution

def detect_duplicates_silver(df: pl.DataFrame) -> Dict:
    """
    Detecta duplicados en Silver por 'id' y por (id, enlace_permanente)
    
    Args:
        df: DataFrame de Silver
        
    Returns:
        Diccionario con información de duplicados
    """
    logger.info("Detectando duplicados en Silver...")
    
    if df.is_empty() or 'id' not in df.columns:
        logger.warning("DataFrame de Silver vacío o sin columna 'id'")
        return {}
    
    # Duplicados por ID
    duplicates_by_id = (
        df.group_by('id')
        .agg(pl.count().alias('count'))
        .filter(pl.col('count') > 1)
        .sort('count', descending=True)
    )
    
    duplicate_ids = duplicates_by_id.get_column('id').to_list() if not duplicates_by_id.is_empty() else []
    
    # Duplicados por (id, enlace_permanente)
    permalink_col = None
    possible_permalink_cols = ['enlace_permanente', 'permalink', 'url']
    for col in possible_permalink_cols:
        if col in df.columns:
            permalink_col = col
            break
    
    duplicates_by_id_permalink = pl.DataFrame()
    if permalink_col:
        duplicates_by_id_permalink = (
            df.group_by(['id', permalink_col])
            .agg(pl.count().alias('count'))
            .filter(pl.col('count') > 1)
            .sort('count', descending=True)
        )
    
    # Calcular registros únicos si se eliminan duplicados por ID
    unique_records_after_dedup = df.get_column('id').n_unique()
    total_records = df.shape[0]
    records_to_remove = total_records - unique_records_after_dedup
    
    duplicate_info = {
        'total_records': total_records,
        'unique_ids': unique_records_after_dedup,
        'duplicates_by_id_count': len(duplicate_ids),
        'duplicates_by_id_list': duplicate_ids,
        'records_after_dedup': unique_records_after_dedup,
        'records_to_remove': records_to_remove,
        'duplicates_by_id_permalink_count': duplicates_by_id_permalink.shape[0] if not duplicates_by_id_permalink.is_empty() else 0,
        'duplicates_by_id_df': duplicates_by_id,
        'duplicates_by_id_permalink_df': duplicates_by_id_permalink
    }
    
    return duplicate_info

def print_summary_tables(bronze_df: pl.DataFrame, silver_df: pl.DataFrame, 
                        bronze_metrics: Dict, silver_metrics: Dict,
                        bronze_distribution: pl.DataFrame, silver_distribution: pl.DataFrame,
                        duplicate_info: Dict):
    """
    Imprime tablas resumen de análisis
    """
    print("\n" + "="*80)
    print("                    RESUMEN DE ANÁLISIS DE DATOS")
    print("="*80)
    
    # Métricas generales
    print("\n📊 MÉTRICAS GENERALES:")
    print("-" * 70)
    print(f"{'Layer':<10} {'Archivos':<10} {'Exitosos':<10} {'Fallidos':<10} {'Registros':<15} {'Columnas':<10}")
    print("-" * 70)
    print(f"{'Bronze':<10} {bronze_metrics.get('total_files', 0):<10} {bronze_metrics.get('successful_files', 0):<10} {bronze_metrics.get('failed_files', 0):<10} {bronze_metrics.get('total_records', 0):,<15} {bronze_metrics.get('total_columns', 0):<10}")
    print(f"{'Silver':<10} {silver_metrics.get('total_files', 0):<10} {silver_metrics.get('successful_files', 0):<10} {silver_metrics.get('failed_files', 0):<10} {silver_metrics.get('total_records', 0):,<15} {silver_metrics.get('total_columns', 0):<10}")
    
    # Distribución por subreddit - Top 10
    if not bronze_distribution.is_empty():
        print("\n📈 TOP 10 SUBREDDITS - BRONZE:")
        print("-" * 60)
        print(bronze_distribution.head(10).to_pandas().to_string(index=False))
    
    if not silver_distribution.is_empty():
        print("\n📈 TOP 10 SUBREDDITS - SILVER:")
        print("-" * 60)
        print(silver_distribution.head(10).to_pandas().to_string(index=False))
    
    # Información de duplicados
    if duplicate_info:
        print("\n🔍 ANÁLISIS DE DUPLICADOS EN SILVER:")
        print("-" * 50)
        print(f"Total de registros: {duplicate_info['total_records']:,}")
        print(f"IDs únicos: {duplicate_info['unique_ids']:,}")
        print(f"Registros duplicados por ID: {duplicate_info['duplicates_by_id_count']:,}")
        print(f"Registros después de eliminar duplicados: {duplicate_info['records_after_dedup']:,}")
        print(f"Registros a eliminar: {duplicate_info['records_to_remove']:,}")
        print(f"Porcentaje de duplicación: {(duplicate_info['records_to_remove'] / duplicate_info['total_records'] * 100):.2f}%")
        
        if duplicate_info['duplicates_by_id_permalink_count'] > 0:
            print(f"Duplicados por (ID, permalink): {duplicate_info['duplicates_by_id_permalink_count']:,}")
        
        # Mostrar algunos ejemplos de IDs duplicados
        if duplicate_info['duplicates_by_id_list']:
            print(f"\n🔍 Ejemplos de IDs duplicados (primeros 10):")
            duplicates_df = duplicate_info['duplicates_by_id_df']
            if not duplicates_df.is_empty():
                print(duplicates_df.head(10).to_pandas().to_string(index=False))

def save_duplicate_ids_csv(duplicate_info: Dict, output_path: Path):
    """
    Guarda los IDs duplicados en un archivo CSV
    """
    if not duplicate_info or not duplicate_info.get('duplicates_by_id_list'):
        logger.info("No hay IDs duplicados para guardar")
        return
    
    try:
        # Crear DataFrame con IDs duplicados y sus conteos
        duplicates_df = duplicate_info['duplicates_by_id_df']
        
        # Guardar como CSV
        duplicates_df.write_csv(output_path)
        logger.info(f"IDs duplicados guardados en: {output_path}")
        print(f"\n💾 IDs duplicados guardados en: {output_path}")
        
    except Exception as e:
        logger.error(f"Error guardando CSV de duplicados: {e}")

def main():
    """
    Función principal
    """
    # Configurar rutas
    base_path = Path(__file__).parent.parent
    bronze_path = base_path / "data" / "bronze"
    silver_path = base_path / "data" / "silver"
    output_path = base_path / "reports" / "duplicados_silver.csv"
    
    # Crear directorio de reportes si no existe
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    print("🚀 Iniciando análisis de capas Bronze y Silver...")
    
    # Encontrar archivos parquet
    bronze_files = find_parquet_files(bronze_path)
    silver_files = find_parquet_files(silver_path)
    
    # Analizar Bronze
    bronze_df, bronze_metrics = analyze_layer_data(bronze_files, "Bronze")
    bronze_distribution = analyze_subreddit_distribution(bronze_df, "Bronze")
    
    # Analizar Silver
    silver_df, silver_metrics = analyze_layer_data(silver_files, "Silver")
    silver_distribution = analyze_subreddit_distribution(silver_df, "Silver")
    
    # Detectar duplicados en Silver
    duplicate_info = detect_duplicates_silver(silver_df)
    
    # Imprimir resúmenes
    print_summary_tables(
        bronze_df, silver_df,
        bronze_metrics, silver_metrics,
        bronze_distribution, silver_distribution,
        duplicate_info
    )
    
    # Guardar CSV con duplicados
    save_duplicate_ids_csv(duplicate_info, output_path)
    
    print("\n✅ Análisis completado!")

if __name__ == "__main__":
    main()
