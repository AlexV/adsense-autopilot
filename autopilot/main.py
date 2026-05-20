"""
main.py — AdSense Autopilot
Ejecuta: python main.py

Flujo completo:
  1. Busca nichos automáticamente con Google Trends + Autocomplete
  2. Te muestra el top 5 y elige el mejor (o tú eliges)
  3. Genera todas las páginas en HTML
  4. Exporta CSV listo para WP All Import
"""

import sys
import os
import pandas as pd
from tqdm import tqdm
from datetime import datetime

# Añadir src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from niche_finder import find_niches, print_top_niches, get_autocomplete_alphabet
from niche_builder import build_combinations, make_content, build_subtopics_from_suggestions

OUTPUT_CSV = "data/wp_import.csv"
NICHE_LOG  = "data/niche_log.json"

def choose_niche(niches):
    """Permite al usuario elegir el nicho o usa el mejor automáticamente"""
    print_top_niches(niches, top=5)
    print("\n¿Qué nicho quieres usar?")
    print("  [1-5] Elige uno de la lista")
    print("  [0]   Usar el #1 automáticamente")
    print("  [m]   Introducir manualmente un keyword\n")

    try:
        choice = input("Opción: ").strip()
    except (EOFError, KeyboardInterrupt):
        choice = "0"

    if choice == "0" or choice == "":
        return niches[0]
    elif choice == "m":
        kw = input("Keyword: ").strip()
        return {"keyword": kw, "pattern_type": "city", "score": 0,
                "details": ["manual"], "suggestions": []}
    elif choice.isdigit() and 1 <= int(choice) <= min(5, len(niches)):
        return niches[int(choice) - 1]
    else:
        return niches[0]

def run():
    os.makedirs("data", exist_ok=True)

    print("\n" + "="*60)
    print("   🚀 ADSENSE AUTOPILOT — Niche Auto-Builder")
    print("="*60)
    print(f"   {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("="*60)

    # ── PASO 1: Encontrar nichos ──────────────────────────────
    print("\n📡 PASO 1: Analizando tendencias y buscando nichos...\n")
    niches = find_niches(max_seeds=15, verbose=True)

    if not niches:
        print("❌ No se pudieron obtener datos. Comprueba tu conexión.")
        return

    # ── PASO 2: Elegir nicho ──────────────────────────────────
    print("\n📌 PASO 2: Selección de nicho")
    chosen = choose_niche(niches)

    keyword      = chosen["keyword"]
    pattern_type = chosen.get("pattern_type", "city")
    suggestions  = chosen.get("suggestions", [])

    print(f"\n✅ Nicho elegido: '{keyword}' | Patrón: {pattern_type}")

    # ── PASO 3: Expandir subtópicos con autocomplete ──────────
    print(f"\n🔎 PASO 3: Expandiendo subtópicos para '{keyword}'...")
    all_suggestions = get_autocomplete_alphabet(keyword)
    all_suggestions = list(set(suggestions + all_suggestions))
    print(f"   {len(all_suggestions)} sugerencias encontradas")

    subtopics = build_subtopics_from_suggestions(keyword, all_suggestions, max_topics=20)
    print(f"   {len(subtopics)} subtópicos únicos extraídos")
    print(f"   Ejemplos: {' | '.join(subtopics[:4])}")

    # ── PASO 4: Generar combinaciones ─────────────────────────
    print(f"\n🔧 PASO 4: Generando combinaciones...")
    combos = build_combinations(keyword, subtopics, pattern_type)
    print(f"   {len(combos):,} páginas a generar")

    # ── PASO 5: Generar contenido ─────────────────────────────
    print(f"\n✍️  PASO 5: Generando contenido HTML...")
    rows = []

    for combo in tqdm(combos, desc="Generando páginas"):
        try:
            content = make_content(combo)
            rows.append({
                "post_title":              combo["title"],
                "post_content":            content,
                "post_status":             "publish",
                "post_type":               "post",
                "post_name":               combo["slug"],
                "tax_input[category]":     keyword.title(),
                "meta:_yoast_wpseo_title":    combo["meta_title"],
                "meta:_yoast_wpseo_metadesc": combo["meta_desc"],
                "meta:rank_math_title":       combo["meta_title"],
                "meta:rank_math_description": combo["meta_desc"],
            })
        except Exception as e:
            print(f"\n⚠️  Error en {combo.get('slug','?')}: {e}")

    # ── PASO 6: Exportar CSV ──────────────────────────────────
    print(f"\n💾 PASO 6: Exportando CSV...")
    df = pd.DataFrame(rows)
    df.to_csv(OUTPUT_CSV, index=False)

    # ── Resumen ───────────────────────────────────────────────
    print("\n" + "="*60)
    print(f"✅ COMPLETADO")
    print(f"   Nicho:    {keyword}")
    print(f"   Patrón:   {pattern_type}")
    print(f"   Páginas:  {len(rows):,}")
    print(f"   CSV:      {OUTPUT_CSV}")
    print(f"   Coste:    $0.00")
    print("="*60)
    print("\n👉 Importa el CSV en WordPress con WP All Import")
    print("   All Import → New Import → Sube wp_import.csv → Entradas → Run\n")

if __name__ == "__main__":
    run()
