#!/usr/bin/env python3
"""
Script de validación completa del proceso de ingesta
Ejecuta: python validate_ingest_process.py
"""

import sys
import os
from pathlib import Path
import polars as pl
import pandas as pd
from datetime import datetime
import json

def main():
    print("🔍 VALIDACIÓN DEL PROCESO DE INGESTA")
    print("=" * 60)
    
    project_root = Path(__file__).parent
    data_bronze = project_root / "data" / "bronze"
    
    # 1. Validar estructura del pipeline según la documentación
    print("\n📁 1. ESTRUCTURA DEL PIPELINE")
    print("-" * 40)
    
    expected_bronze_dirs = [
        "business", "Economics", "Health", "politics", "technews", 
        "technology", "worldnews", "artificial", "Futurology", 
        "noticias_en_espanol", "ecuador", "Tecnologia"
    ]
    
    found_dirs = []
    missing_dirs = []
    
    for dir_name in expected_bronze_dirs:
        dir_path = data_bronze / dir_name
        if dir_path.exists():
            found_dirs.append(dir_name)
            print(f"   ✅ {dir_name}/")
        else:
            missing_dirs.append(dir_name)
            print(f"   ⚠️  {dir_name}/ (no encontrado)")
    
    # 2. Validar archivos parquet recientes
    print(f"\n📊 2. ARCHIVOS DE DATOS RECIENTES")
    print("-" * 40)
    
    parquet_files = []
    total_size = 0
    
    for root, dirs, files in os.walk(data_bronze):
        for file in files:
            if file.endswith('.parquet'):
                file_path = Path(root) / file
                stat = file_path.stat()
                parquet_files.append({
                    'path': str(file_path),
                    'size_mb': stat.st_size / (1024*1024),
                    'modified': datetime.fromtimestamp(stat.st_mtime),
                    'subreddit': Path(root).name
                })
                total_size += stat.st_size
    
    # Ordenar por fecha de modificación
    parquet_files.sort(key=lambda x: x['modified'], reverse=True)
    
    print(f"   📈 Total de archivos parquet: {len(parquet_files)}")
    print(f"   💾 Tamaño total: {total_size / (1024*1024*1024):.2f} GB")
    print(f"   📅 Archivos más recientes:")
    
    for file in parquet_files[:5]:
        print(f"      • {file['path'].split('/')[-1]} ({file['size_mb']:.1f}MB) - {file['modified'].strftime('%Y-%m-%d %H:%M')}")
    
    # 3. Validar contenido de archivos
    print(f"\n🔎 3. VALIDACIÓN DE CONTENIDO")
    print("-" * 40)
    
    sample_files = parquet_files[:3]  # Tomar 3 archivos más recientes
    
    for file_info in sample_files:
        try:
            df = pl.read_parquet(file_info['path'])
            print(f"\n   📄 Archivo: {Path(file_info['path']).name}")
            print(f"      Dimensiones: {df.shape}")
            print(f"      Columnas: {', '.join(df.columns[:8])}")
            
            # Validar campos esperados según documentación
            expected_fields = ['id', 'titulo', 'texto', 'autor', 'subreddit_nombre', 
                             'fecha_creacion', 'puntaje', 'total_comentarios']
            
            missing_fields = [field for field in expected_fields if field not in df.columns]
            if missing_fields:
                print(f"      ⚠️  Campos faltantes: {missing_fields}")
            else:
                print(f"      ✅ Todos los campos esperados presentes")
            
            # Verificar datos válidos
            null_counts = df.null_count()
            total_nulls = sum(null_counts.to_pandas().iloc[0].values)
            print(f"      📊 Valores nulos totales: {total_nulls}")
            
        except Exception as e:
            print(f"   ❌ Error leyendo {file_info['path']}: {e}")
    
    # 4. Validar distribución por subreddit
    print(f"\n📈 4. DISTRIBUCIÓN POR SUBREDDIT")
    print("-" * 40)
    
    subreddit_stats = {}
    for file_info in parquet_files:
        subreddit = file_info['subreddit']
        if subreddit not in subreddit_stats:
            subreddit_stats[subreddit] = {
                'files': 0,
                'total_size_mb': 0,
                'latest': file_info['modified']
            }
        
        subreddit_stats[subreddit]['files'] += 1
        subreddit_stats[subreddit]['total_size_mb'] += file_info['size_mb']
        
        if file_info['modified'] > subreddit_stats[subreddit]['latest']:
            subreddit_stats[subreddit]['latest'] = file_info['modified']
    
    for subreddit, stats in sorted(subreddit_stats.items(), 
                                  key=lambda x: x[1]['total_size_mb'], reverse=True):
        print(f"   📁 {subreddit}:")
        print(f"      Archivos: {stats['files']}")
        print(f"      Tamaño: {stats['total_size_mb']:.1f} MB")
        print(f"      Última actualización: {stats['latest'].strftime('%Y-%m-%d %H:%M')}")
    
    # 5. Verificar configuración del proceso
    print(f"\n⚙️  5. CONFIGURACIÓN DEL PROCESO")
    print("-" * 40)
    
    config_file = project_root / "src" / "config.py"
    if config_file.exists():
        print(f"   ✅ Archivo de configuración encontrado")
        try:
            with open(config_file, 'r') as f:
                config_content = f.read()
                if 'subreddit' in config_content.lower():
                    print(f"   ✅ Configuración de subreddits presente")
                if 'praw' in config_content.lower():
                    print(f"   ✅ Configuración PRAW presente")
        except Exception as e:
            print(f"   ⚠️  Error leyendo configuración: {e}")
    else:
        print(f"   ❌ Archivo de configuración no encontrado")
    
    # 6. Recomendaciones
    print(f"\n💡 6. RECOMENDACIONES")
    print("-" * 40)
    
    if missing_dirs:
        print(f"   📂 Directorios faltantes: {', '.join(missing_dirs)}")
        print(f"      Ejecutar ingesta para estos subreddits")
    
    if len(parquet_files) == 0:
        print(f"   ⚠️  No se encontraron archivos de datos")
        print(f"      Ejecutar: make ingest")
    elif len(parquet_files) < 10:
        print(f"   📈 Pocos archivos de datos ({len(parquet_files)})")
        print(f"      Considerar ejecutar ingesta por más tiempo")
    else:
        print(f"   ✅ Buena cantidad de datos disponibles")
    
    # Verificar datos muy antiguos
    recent_files = [f for f in parquet_files if 
                   (datetime.now() - f['modified']).days <= 7]
    
    if len(recent_files) == 0:
        print(f"   📅 No hay datos recientes (última semana)")
        print(f"      Ejecutar: SHOW_PROGRESS=true make ingest")
    else:
        print(f"   ✅ {len(recent_files)} archivos recientes disponibles")
    
    print("\n" + "=" * 60)
    print("🎯 RESUMEN DE VALIDACIÓN")
    
    issues = 0
    if missing_dirs:
        issues += len(missing_dirs)
    if len(parquet_files) == 0:
        issues += 1
    if len(recent_files) == 0:
        issues += 1
        
    if issues == 0:
        print("✅ Proceso de ingesta funcionando correctamente")
        print("🚀 Pipeline listo para siguiente etapa (Silver)")
    else:
        print(f"⚠️  {issues} problemas identificados")
        print("🔧 Revisar recomendaciones arriba")

if __name__ == "__main__":
    main()
