"""
niche_finder.py
Encuentra nichos con potencial programático basándose en:
1. Google Autocomplete (gratis, sin key)
2. Google Trends via pytrends
3. Scoring automático de potencial SEO

Un "nicho programático" es aquel con patrón repetible:
  "[keyword] in [city]", "[keyword] [year]", "[A] vs [B]", etc.
"""

import requests
import json
import time
import random
import itertools
from collections import defaultdict

# ─── Semillas de búsqueda ───────────────────────────────────
# Categorías con probado potencial programático en inglés
SEED_CATEGORIES = {
    "finance":     ["average salary", "cost of living", "minimum wage", "median income", "hourly rate"],
    "housing":     ["average rent", "home prices", "property tax", "cost of house", "apartment cost"],
    "education":   ["best schools", "average gpa", "college acceptance rate", "student loan", "tuition cost"],
    "health":      ["average wait time", "hospital rating", "health insurance cost", "doctor salary", "therapy cost"],
    "population":  ["population of", "crime rate in", "unemployment rate", "poverty rate", "demographics of"],
    "weather":     ["average temperature", "rainfall in", "snowfall in", "humidity in", "weather in"],
    "business":    ["average revenue", "business license cost", "llc cost", "tax rate in", "permit cost"],
    "travel":      ["best time to visit", "how long to drive", "flight cost", "hotel prices in", "things to do in"],
    "food":        ["average cost of groceries", "cheapest cities", "restaurant prices", "food cost"],
    "jobs":        ["jobs in", "hiring in", "remote jobs", "entry level jobs", "work from home jobs"],
}

# Modificadores que crean el patrón programático
MODIFIERS = {
    "location":    ["in [city]", "by state", "by city", "near me"],
    "time":        ["in [year]", "per month", "per hour", "per week"],
    "comparison":  ["vs", "compared to", "difference between"],
    "qualifier":   ["average", "median", "highest", "lowest", "best", "worst"],
}

# Ciudades/estados para detectar patrones location-based
LOCATION_SIGNALS = [
    "in new york", "in california", "in texas", "in florida",
    "in chicago", "in los angeles", "in houston", "in phoenix",
    "by state", "by city", "in the us", "in america"
]

YEAR_SIGNALS = ["2024", "2025", "2026", "this year", "per year"]

# ─── Google Autocomplete ─────────────────────────────────────

def get_autocomplete(query, lang="en", country="us"):
    """Obtiene sugerencias de Google Autocomplete"""
    url = "https://suggestqueries.google.com/complete/search"
    params = {
        "client": "firefox",
        "q": query,
        "hl": lang,
        "gl": country,
    }
    try:
        r = requests.get(url, params=params, timeout=8,
                        headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code == 200:
            data = json.loads(r.text)
            return data[1] if len(data) > 1 else []
    except:
        pass
    return []

def get_autocomplete_alphabet(seed):
    """Expande una semilla con todas las letras del alfabeto"""
    suggestions = []
    for letter in "abcdefghijklmnoprstw":  # letras más comunes
        results = get_autocomplete(f"{seed} {letter}")
        suggestions.extend(results)
        time.sleep(0.15)
    return list(set(suggestions))

# ─── Scoring de potencial programático ──────────────────────

def score_niche(keyword, suggestions):
    """
    Puntúa un nicho según su potencial para SEO programático
    Criterios:
    - ¿Tiene patrón location-based? (alto valor)
    - ¿Tiene patrón year-based? (buen valor)
    - ¿Cuántas variaciones tiene autocomplete? (proxy de volumen)
    - ¿Es informacional? (mejor para AdSense)
    """
    score = 0
    details = []

    # Patrón location (máximo valor)
    location_count = sum(1 for s in suggestions
                        if any(loc in s.lower() for loc in LOCATION_SIGNALS))
    if location_count >= 3:
        score += 40
        details.append(f"location-based ({location_count} variantes)")
    elif location_count >= 1:
        score += 20
        details.append(f"semi-location ({location_count} variantes)")

    # Patrón year/time
    year_count = sum(1 for s in suggestions
                    if any(y in s for y in YEAR_SIGNALS))
    if year_count >= 2:
        score += 20
        details.append(f"time-based ({year_count} variantes)")

    # Volumen de sugerencias (proxy de búsquedas)
    vol_score = min(len(suggestions) * 2, 30)
    score += vol_score
    details.append(f"{len(suggestions)} sugerencias autocomplete")

    # Informacional (mejor RPM en AdSense)
    info_words = ["how much", "average", "cost", "salary", "price",
                  "rate", "what is", "how long", "when is"]
    if any(w in keyword.lower() for w in info_words):
        score += 15
        details.append("keyword informacional (RPM alto)")

    # Comparación (buen patrón programático)
    if " vs " in keyword.lower() or "compare" in keyword.lower():
        score += 10
        details.append("patrón comparación")

    return score, details

# ─── Identificar el patrón programático ─────────────────────

def identify_pattern(keyword, suggestions):
    """Identifica qué tipo de patrón programático tiene el nicho"""

    location_hits = [s for s in suggestions
                    if any(loc in s.lower() for loc in LOCATION_SIGNALS)]
    year_hits = [s for s in suggestions
                if any(y in s for y in YEAR_SIGNALS)]

    if len(location_hits) >= 3:
        # Detectar si es "keyword in [city]" o "keyword in [state]"
        city_pattern = any("in new york" in s or "in chicago" in s
                          or "in los angeles" in s for s in location_hits)
        if city_pattern:
            return "city", f'"{keyword} in [City], [State]"'
        return "state", f'"{keyword} by [State]"'

    if len(year_hits) >= 2:
        return "year", f'"{keyword} in [Year]"'

    # Patrón VS
    vs_hits = [s for s in suggestions if " vs " in s.lower()]
    if len(vs_hits) >= 3:
        return "comparison", f'"{keyword} vs [Alternative]"'

    return "general", f'"{keyword} [Modifier]"'

# ─── Estimar páginas posibles ────────────────────────────────

def estimate_pages(pattern_type):
    estimates = {
        "city":       (1000, 5000,  "30 trabajos/temas × 50 ciudades"),
        "state":      (300,  1500,  "30 temas × 50 estados"),
        "year":       (200,  1000,  "50 temas × 20 años"),
        "comparison": (500,  3000,  "comparativas entre variantes"),
        "general":    (200,  800,   "variantes del tema"),
    }
    return estimates.get(pattern_type, (100, 500, "variantes"))

# ─── Main: buscar nichos ─────────────────────────────────────

def find_niches(max_seeds=15, verbose=True):
    """
    Busca nichos programáticos automáticamente
    Returns: lista de nichos ordenados por score
    """
    if verbose:
        print("🔍 Buscando nichos con potencial programático...\n")

    niches = []
    seeds_tested = 0

    # Iterar por categorías y semillas
    all_seeds = [(cat, seed) for cat, seeds in SEED_CATEGORIES.items()
                 for seed in seeds]
    random.shuffle(all_seeds)  # variedad en cada ejecución

    for category, seed in all_seeds[:max_seeds]:
        if verbose:
            print(f"   Analizando: '{seed}'...", end=" ", flush=True)

        suggestions = get_autocomplete(seed)
        if not suggestions:
            if verbose: print("sin datos")
            time.sleep(1)
            continue

        score, details = score_niche(seed, suggestions)
        pattern_type, pattern_str = identify_pattern(seed, suggestions)
        pages_min, pages_max, pages_desc = estimate_pages(pattern_type)

        niche = {
            "keyword":      seed,
            "category":     category,
            "score":        score,
            "pattern_type": pattern_type,
            "pattern_str":  pattern_str,
            "pages_min":    pages_min,
            "pages_max":    pages_max,
            "pages_desc":   pages_desc,
            "details":      details,
            "suggestions":  suggestions[:8],  # muestra top 8
        }
        niches.append(niche)
        seeds_tested += 1

        if verbose:
            print(f"score {score} | {pattern_str}")

        time.sleep(0.3)

    # Ordenar por score
    niches.sort(key=lambda x: x["score"], reverse=True)

    if verbose:
        print(f"\n✅ {seeds_tested} semillas analizadas")

    return niches

def print_top_niches(niches, top=5):
    """Imprime los mejores nichos de forma legible"""
    print("\n" + "="*60)
    print(f"   🏆 TOP {top} NICHOS CON MAYOR POTENCIAL")
    print("="*60)

    for i, n in enumerate(niches[:top], 1):
        print(f"\n#{i} — '{n['keyword'].upper()}'")
        print(f"   Categoría:  {n['category']}")
        print(f"   Score:      {n['score']}/100")
        print(f"   Patrón:     {n['pattern_str']}")
        print(f"   Páginas:    {n['pages_min']:,}–{n['pages_max']:,} ({n['pages_desc']})")
        print(f"   Por qué:    {' | '.join(n['details'])}")
        print(f"   Ejemplos:   {' / '.join(n['suggestions'][:3])}")

    print("\n" + "="*60)

if __name__ == "__main__":
    niches = find_niches(max_seeds=15)
    print_top_niches(niches, top=5)
