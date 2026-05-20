# 🚀 AdSense Autopilot

Motor de SEO programático que **encuentra nichos automáticamente** según tendencias reales y genera miles de páginas para WordPress. Sin API de pago. Sin coste de generación.

---

## ¿Cómo funciona?

```
Google Autocomplete → Niche Finder → Scoring automático
       ↓
   Top 5 nichos con mayor potencial
       ↓
   Tú eliges (o elige solo el #1)
       ↓
   Genera 500–5.000 páginas HTML
       ↓
   CSV listo para WP All Import
```

---

## ⚡ Quickstart

```bash
# 1. Clonar
git clone https://github.com/TU_USUARIO/adsense-autopilot.git
cd adsense-autopilot

# 2. Instalar dependencias
python -m pip install -r requirements.txt

# 3. Ejecutar
python main.py
```

El sistema busca nichos, te muestra el top 5, generas las páginas y exporta el CSV.

---

## 📥 Importar en WordPress

1. Plugin: **WP All Import** (gratis)
2. `All Import → New Import → Cargar archivo`
3. Sube `data/wp_import.csv` → tipo **Entradas**
4. Run Import

---

## 📁 Estructura

```
adsense-autopilot/
├── main.py                    ← EJECUTAR ESTO
├── requirements.txt
├── .gitignore
├── src/
│   ├── niche_finder.py        ← Busca nichos con Google Autocomplete
│   └── niche_builder.py       ← Genera páginas para cualquier nicho
└── data/
    └── wp_import.csv          ← CSV generado (no en repo)
```

---

## 🔍 Cómo encuentra los nichos

El sistema analiza **15 categorías** (finanzas, vivienda, salud, educación, trabajo, viajes...) y para cada semilla:

1. Consulta Google Autocomplete en tiempo real
2. Detecta si tiene **patrón programático** (location, year, comparison)
3. Asigna un **score 0–100** según potencial
4. Te muestra el top 5

**Ejemplo de output:**
```
#1 — 'AVERAGE RENT'
   Score:    85/100
   Patrón:   "average rent in [City], [State]"
   Páginas:  1.000–5.000
   Por qué:  location-based (12 variantes) | keyword informacional (RPM alto)
```

---

## 📊 Patrones soportados

| Patrón | Ejemplo | Páginas |
|--------|---------|---------|
| `city` | "Average rent in Austin, TX" | 1k–5k |
| `state` | "Crime rate in California" | 300–1.5k |
| `year` | "Minimum wage in 2024" | 200–1k |

---

## 💰 Roadmap

| Mes | Tráfico | Ingresos |
|-----|---------|---------|
| 1–3 | Indexando | Solicitar AdSense |
| 4–6 | 5k–20k/mes | €20–150/mes |
| 7–12 | 20k–80k/mes | €150–800/mes (Ezoic) |
| 12+ | 80k+/mes | €800–2.000+/mes (Mediavine) |

---

## 🔁 Ejecutar múltiples nichos

Cada ejecución de `python main.py` genera un CSV para un nicho distinto. Puedes tener tantos WordPress como quieras, cada uno con su propio nicho.

---

*AdSense Autopilot v2.0 — Programmatic SEO, zero API cost*
