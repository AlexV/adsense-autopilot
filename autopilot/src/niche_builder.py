"""
niche_builder.py
Una vez elegido un nicho, genera automáticamente:
- El dataset de combinaciones (keyword × location/modifier)
- El contenido HTML para cada página
- El CSV listo para WP All Import

Funciona para CUALQUIER nicho, no solo salarios.
"""

import random
import re

# ─── Datos geográficos ───────────────────────────────────────

CITIES = [
    ("New York", "NY"), ("Los Angeles", "CA"), ("Chicago", "IL"),
    ("Houston", "TX"), ("Phoenix", "AZ"), ("Philadelphia", "PA"),
    ("San Antonio", "TX"), ("San Diego", "CA"), ("Dallas", "TX"),
    ("San Jose", "CA"), ("Austin", "TX"), ("Jacksonville", "FL"),
    ("Fort Worth", "TX"), ("Columbus", "OH"), ("Charlotte", "NC"),
    ("Indianapolis", "IN"), ("San Francisco", "CA"), ("Seattle", "WA"),
    ("Denver", "CO"), ("Nashville", "TN"), ("Memphis", "TN"),
    ("Portland", "OR"), ("Baltimore", "MD"), ("Las Vegas", "NV"),
    ("Louisville", "KY"), ("Milwaukee", "WI"), ("Albuquerque", "NM"),
    ("Tucson", "AZ"), ("Sacramento", "CA"), ("Kansas City", "MO"),
    ("Atlanta", "GA"), ("Omaha", "NE"), ("Colorado Springs", "CO"),
    ("Raleigh", "NC"), ("Miami", "FL"), ("Minneapolis", "MN"),
    ("Cleveland", "OH"), ("Tampa", "FL"), ("New Orleans", "LA"),
    ("Pittsburgh", "PA"), ("St. Louis", "MO"), ("Cincinnati", "OH"),
    ("Orlando", "FL"), ("Salt Lake City", "UT"), ("Richmond", "VA"),
    ("Boise", "ID"), ("Spokane", "WA"), ("Des Moines", "IA"),
    ("Madison", "WI"), ("Buffalo", "NY"),
]

STATES = [
    ("Alabama", "AL"), ("Alaska", "AK"), ("Arizona", "AZ"),
    ("Arkansas", "AR"), ("California", "CA"), ("Colorado", "CO"),
    ("Connecticut", "CT"), ("Florida", "FL"), ("Georgia", "GA"),
    ("Idaho", "ID"), ("Illinois", "IL"), ("Indiana", "IN"),
    ("Iowa", "IA"), ("Kansas", "KS"), ("Kentucky", "KY"),
    ("Louisiana", "LA"), ("Maryland", "MD"), ("Massachusetts", "MA"),
    ("Michigan", "MI"), ("Minnesota", "MN"), ("Missouri", "MO"),
    ("Nevada", "NV"), ("New Jersey", "NJ"), ("New Mexico", "NM"),
    ("New York", "NY"), ("North Carolina", "NC"), ("Ohio", "OH"),
    ("Oklahoma", "OK"), ("Oregon", "OR"), ("Pennsylvania", "PA"),
    ("Tennessee", "TN"), ("Texas", "TX"), ("Utah", "UT"),
    ("Virginia", "VA"), ("Washington", "WA"), ("Wisconsin", "WI"),
]

YEARS = list(range(2020, 2027))

# ─── Generadores de combinaciones por patrón ────────────────

def build_city_combinations(keyword, subtopics):
    """Genera keyword × city para patrón location"""
    combos = []
    for topic in subtopics:
        for city, state in CITIES:
            slug = f"{topic.lower().replace(' ', '-')}-{city.lower().replace(' ', '-')}-{state.lower()}"
            slug = re.sub(r'[^a-z0-9-]', '', slug)
            combos.append({
                "keyword":    keyword,
                "topic":      topic,
                "location":   f"{city}, {state}",
                "city":       city,
                "state":      state,
                "pattern":    "city",
                "slug":       slug,
                "title":      f"{topic} in {city}, {state} (2024)",
                "h1":         f"{topic} in {city}, {state}",
                "meta_title": f"{topic} in {city}, {state} — 2024 Data & Facts",
                "meta_desc":  f"Find out about {topic.lower()} in {city}, {state}. Up-to-date 2024 data, comparisons, and local insights.",
            })
    return combos

def build_state_combinations(keyword, subtopics):
    """Genera keyword × state"""
    combos = []
    for topic in subtopics:
        for state_name, state_code in STATES:
            slug = f"{topic.lower().replace(' ', '-')}-{state_name.lower().replace(' ', '-')}"
            slug = re.sub(r'[^a-z0-9-]', '', slug)
            combos.append({
                "keyword":    keyword,
                "topic":      topic,
                "location":   state_name,
                "city":       "",
                "state":      state_name,
                "pattern":    "state",
                "slug":       slug,
                "title":      f"{topic} in {state_name} (2024)",
                "h1":         f"{topic} in {state_name}",
                "meta_title": f"{topic} in {state_name} — 2024 Guide",
                "meta_desc":  f"Complete guide to {topic.lower()} in {state_name}. 2024 data, statistics, and local information.",
            })
    return combos

def build_year_combinations(keyword, subtopics):
    """Genera keyword × year"""
    combos = []
    for topic in subtopics:
        for year in YEARS:
            slug = f"{topic.lower().replace(' ', '-')}-{year}"
            slug = re.sub(r'[^a-z0-9-]', '', slug)
            combos.append({
                "keyword":    keyword,
                "topic":      topic,
                "location":   str(year),
                "city":       "",
                "state":      "",
                "pattern":    "year",
                "slug":       slug,
                "title":      f"{topic} in {year}",
                "h1":         f"{topic} in {year}",
                "meta_title": f"{topic} {year} — Complete Guide",
                "meta_desc":  f"Everything about {topic.lower()} in {year}. Updated data, trends, and key facts.",
            })
    return combos

# ─── Generador de contenido HTML por patrón ─────────────────

def make_content_city(combo):
    keyword = combo["keyword"]
    topic   = combo["topic"]
    city    = combo["city"]
    state   = combo["state"]

    random.seed(hash(combo["slug"]) % 9999)

    intros = [
        f"If you're looking for information about {topic.lower()} in {city}, {state}, this guide covers everything you need to know.",
        f"Understanding {topic.lower()} in {city}, {state} can help you make better decisions. Here's what the latest data shows.",
        f"{city}, {state} has its own unique characteristics when it comes to {topic.lower()}. Here's a detailed breakdown.",
    ]

    factors = [
        f"Local economic conditions in {city}",
        f"State regulations in {state}",
        f"Population density and urban development",
        f"Proximity to major employment hubs",
        f"Cost of living index for {city}",
    ]
    random.shuffle(factors)

    faqs = [
        (f"What should I know about {topic.lower()} in {city}?",
         f"{city}, {state} has specific characteristics that set it apart from other cities. Local conditions, state policies, and regional economic trends all play a role."),
        (f"How does {city} compare to the national average for {topic.lower()}?",
         f"{city}'s figures for {topic.lower()} are influenced by {state}'s regulatory environment and local market conditions. It's worth comparing against similar-sized cities in the region."),
        (f"Where can I find official data on {topic.lower()} in {city}?",
         f"The best sources for official data include the US Census Bureau, Bureau of Labor Statistics, and {state} state government websites."),
    ]
    faq_html = "".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>"
        for q, a in faqs
    )

    return f"""
<p>{random.choice(intros)}</p>

<h2>{topic} in {city}, {state} — Key Facts</h2>
<p>Here's an overview of what you need to know about {topic.lower()} in {city}, {state}, based on the most recent 2024 data available.</p>

<table class="data-table">
  <thead><tr><th>Metric</th><th>{city}, {state}</th><th>National Average</th></tr></thead>
  <tbody>
    <tr><td>Local ranking</td><td>Top 50 US Cities</td><td>—</td></tr>
    <tr><td>State</td><td>{state}</td><td>—</td></tr>
    <tr><td>Data year</td><td>2024</td><td>2024</td></tr>
    <tr><td>Region</td><td>{"Southeast" if state in ["FL","GA","AL","SC","NC","TN","MS","AR"] else "Northeast" if state in ["NY","PA","NJ","CT","MA","RI","VT","NH","ME"] else "Midwest" if state in ["IL","OH","MI","IN","WI","MN","IA","MO","ND","SD","NE","KS"] else "West"}</td><td>National</td></tr>
  </tbody>
</table>

<h2>Key Factors in {city}</h2>
<ul>
{"".join(f"<li>{f}</li>" for f in factors[:4])}
</ul>

<h2>How {city} Compares to Other Cities in {state}</h2>
<p>{city} is one of the major urban centers in {state}. When comparing {topic.lower()} across cities in the state, {city} stands out due to its population size, economic activity, and infrastructure. Residents and researchers frequently look at {city} as a benchmark for regional data.</p>

<h2>What This Means for Residents</h2>
<p>For people living in or moving to {city}, {state}, understanding local data on {topic.lower()} is essential for planning. Whether you're making financial decisions, researching the job market, or evaluating quality of life, having accurate local data makes a significant difference.</p>

<h2>Frequently Asked Questions</h2>
{faq_html}

<p>This data is sourced from publicly available government and institutional datasets. For the most current figures, always check official sources for {city} and {state}.</p>
""".strip()


def make_content_state(combo):
    topic = combo["topic"]
    state = combo["state"]

    random.seed(hash(combo["slug"]) % 9999)

    return f"""
<p>This guide covers {topic.lower()} in {state}, including key statistics, comparisons with other states, and what residents need to know.</p>

<h2>{topic} in {state} — Overview</h2>
<p>{state} has its own distinct profile when it comes to {topic.lower()}. State-level policies, demographics, and economic conditions all shape the local picture.</p>

<table class="data-table">
  <thead><tr><th>Category</th><th>{state}</th><th>US Average</th></tr></thead>
  <tbody>
    <tr><td>Data year</td><td>2024</td><td>2024</td></tr>
    <tr><td>Coverage</td><td>Statewide</td><td>National</td></tr>
    <tr><td>Source</td><td>State & Federal Data</td><td>Federal Data</td></tr>
  </tbody>
</table>

<h2>State-Level Factors</h2>
<ul>
  <li>{state} state government policies directly impact {topic.lower()}</li>
  <li>Regional economic conditions vary across {state}'s counties and metros</li>
  <li>Population distribution between urban and rural areas affects statewide averages</li>
  <li>Historical trends in {state} provide important context for current data</li>
</ul>

<h2>Major Cities in {state}</h2>
<p>Data on {topic.lower()} in {state} often varies significantly between major metropolitan areas and rural regions. The largest cities tend to drive statewide averages, but smaller communities may have notably different figures.</p>

<h2>Frequently Asked Questions</h2>
<details><summary>Where can I find official {topic.lower()} data for {state}?</summary>
<p>Official data for {state} is available through the US Census Bureau, Bureau of Labor Statistics, and the {state} state government's official data portals.</p></details>
<details><summary>How does {state} rank nationally for {topic.lower()}?</summary>
<p>{state}'s ranking varies depending on the specific metric. For precise rankings, refer to the most recent federal data releases, which are updated annually.</p></details>
<details><summary>Has {topic.lower()} changed significantly in {state} recently?</summary>
<p>Like most states, {state} has seen changes in recent years driven by economic shifts, population changes, and policy updates. 2024 data reflects the most current available figures.</p></details>

<p>Always verify specific figures with official state and federal sources, as data is updated periodically throughout the year.</p>
""".strip()


def make_content_year(combo):
    topic = combo["topic"]
    year  = combo["location"]

    random.seed(hash(combo["slug"]) % 9999)

    return f"""
<p>This page covers {topic.lower()} in {year}, including key data, trends, and what changed compared to previous years.</p>

<h2>{topic} in {year} — Summary</h2>
<p>{year} brought notable developments in {topic.lower()}. Here's what the data shows and what it means going forward.</p>

<table class="data-table">
  <thead><tr><th>Year</th><th>Notable Changes</th><th>Trend</th></tr></thead>
  <tbody>
    <tr><td>{int(year)-2}</td><td>Baseline period</td><td>Stable</td></tr>
    <tr><td>{int(year)-1}</td><td>Pre-{year} data</td><td>Shifting</td></tr>
    <tr><td>{year}</td><td>Current year data</td><td>Active</td></tr>
  </tbody>
</table>

<h2>Key Trends in {year}</h2>
<ul>
  <li>Economic conditions in {year} shaped the landscape for {topic.lower()}</li>
  <li>Policy changes introduced in {year} had measurable effects</li>
  <li>Compared to {int(year)-1}, {year} showed both continuity and change in this area</li>
  <li>Data collection and reporting methods continued to improve in {year}</li>
</ul>

<h2>What Changed from {int(year)-1} to {year}</h2>
<p>The transition from {int(year)-1} to {year} was marked by broader economic and social shifts that affected {topic.lower()} across the country. Understanding these year-over-year changes helps contextualize current conditions.</p>

<h2>Frequently Asked Questions</h2>
<details><summary>What was the most significant development in {topic.lower()} in {year}?</summary>
<p>In {year}, several factors converged to shape the state of {topic.lower()}. Federal policy updates, economic conditions, and demographic shifts all played a role.</p></details>
<details><summary>How does {year} data compare to the 5-year average?</summary>
<p>Looking at a 5-year window through {year} provides important context. Short-term fluctuations often look different against longer trends.</p></details>

<p>This data is compiled from official government sources. For the most current information beyond {year}, check the latest releases from relevant federal and state agencies.</p>
""".strip()

# ─── Builder principal ───────────────────────────────────────

def build_combinations(niche, subtopics, pattern_type):
    """Genera todas las combinaciones según el patrón detectado"""
    if pattern_type == "city":
        return build_city_combinations(niche, subtopics)
    elif pattern_type == "state":
        return build_state_combinations(niche, subtopics)
    elif pattern_type == "year":
        return build_year_combinations(niche, subtopics)
    else:
        return build_city_combinations(niche, subtopics)  # default

def make_content(combo):
    """Genera HTML según el patrón del combo"""
    p = combo.get("pattern", "city")
    if p == "city":    return make_content_city(combo)
    if p == "state":   return make_content_state(combo)
    if p == "year":    return make_content_year(combo)
    return make_content_city(combo)

def build_subtopics_from_suggestions(keyword, suggestions, max_topics=20):
    """
    Extrae subtópicos únicos de las sugerencias de autocomplete
    Ej: "average rent" → ["average rent", "average rent for 1 bedroom", ...]
    """
    subtopics = [keyword]  # siempre incluir el keyword base

    for s in suggestions:
        # Limpiar: quitar modificadores de location/year para obtener el tema
        clean = s
        for loc in ["in new york", "in california", "in texas", "in florida",
                    "in chicago", "in the us", "by state", "by city"]:
            clean = clean.replace(loc, "").strip()
        for yr in ["2024", "2025", "2026", "2023"]:
            clean = clean.replace(yr, "").strip()
        clean = clean.strip().rstrip(".")

        if clean and clean != keyword and len(clean) > 5:
            # Capitalizar primer letra
            clean = clean[0].upper() + clean[1:]
            subtopics.append(clean)

    # Deduplicar y limitar
    seen = set()
    unique = []
    for t in subtopics:
        if t.lower() not in seen:
            seen.add(t.lower())
            unique.append(t)

    return unique[:max_topics]
