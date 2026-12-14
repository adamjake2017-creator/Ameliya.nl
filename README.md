# Soul Reports — Gebruikshandleiding

Persoonlijke, poëtische rapporten op basis van Human Design, Gene Keys en Birth Charts.

---

## Hoe het werkt (zonder Python)

Je hebt geen technische kennis nodig. Volg deze drie stappen:

### Stap 1 — Maak een map aan voor de persoon

Maak in `soul-reports/input/` een nieuwe map aan met de naam van de persoon.
Gebruik geen spaties — gebruik een underscore of koppelteken.

**Voorbeeld:**
```
soul-reports/
  input/
    fatima_el_amrani/
    jan_de_vries/
    sarah_johnson/
```

### Stap 2 — Voeg de profielen en de intake toe

Maak in de map van de persoon deze bestanden aan:

```
input/fatima_el_amrani/
  human_design.pdf   ← of .md, HD-profiel van Mybodygraph of Genetic Matrix
  gene_keys.pdf      ← of .md, Gene Keys profiel
  birth_chart.pdf    ← of .md, geboortehoroscoop van Astro.com of vergelijkbaar
  intake.md          ← ingevuld intakeformulier (sterk aanbevolen)
```

**Het intakeformulier (intake.md)**

Kopieer het bestand `input/_template/intake.md` naar de map van de persoon en laat de klant de vragen invullen: eerst de vijf kernvragen, daarna optioneel een persoonlijke verdieping (gemoedstoestand, woonland, een dier/kleur/quote die bij hen past, een specifieke vraag). Het rapport wordt hierdoor persoonlijker en directer, de klant herkent er zichzelf direct in, omdat zijn of haar eigen woorden en situatie erin verwerkt zijn.

Het intakeformulier is optioneel. Zonder intake wordt het rapport gegenereerd op basis van de drie profielbestanden alleen.

**Wat mag er in de profielbestanden staan?**

- PDF of platte tekst, beide werken
- Kopieer gewoon wat je hebt vanuit Mybodygraph, Genetic Matrix, Astro.com, etc.
- Hoe meer detail, hoe rijker het rapport

### Stap 3 — Vraag het rapport aan

Zeg gewoon in dit gesprek:

> *"Genereer een rapport voor Fatima El Amrani"*

Claude leest de bestanden automatisch en schrijft het volledige rapport.
Output verschijnt in `soul-reports/output/` als:
- `fatima_el_amrani_rapport.md` — Markdown versie
- `fatima_el_amrani_rapport.html` — Visuele versie (open in browser)

---

## Mapstructuur

```
soul-reports/
├── CLAUDE.md              ← Vaste schrijfstijl-regels (niet wijzigen)
├── README.md              ← Dit bestand
├── generate_report.py     ← Python-script voor automatisering (optioneel)
├── templates/
│   └── report.html        ← HTML-opmaak template
├── input/
│   ├── _template/
│   │   └── intake.md      ← Kopieer dit naar elke nieuwe persoon
│   └── [naam_persoon]/    ← Voeg hier nieuwe personen toe
│       ├── human_design.pdf
│       ├── gene_keys.pdf
│       ├── birth_chart.pdf
│       └── intake.md      ← Ingevuld door de klant
└── output/
    └── [naam]_rapport.html ← Gegenereerde rapporten
```

---

## Visueel rapport bekijken (claude.ai/design)

Na het genereren:
1. Open `output/naam_rapport.html` in je browser — het rapport is al visueel mooi
2. Of: kopieer de HTML en plak het in claude.ai als artifact voor een live preview

---

## Optioneel: Python voor automatisering

Als je later Python installeert (python.org), kun je rapporten ook via de terminal genereren:

```bash
pip install anthropic
$env:ANTHROPIC_API_KEY = "sk-ant-..."
python generate_report.py "Naam Persoon"
```

---

## Tips voor goede inputbestanden

- **Human Design**: voeg toe — type, autoriteit, profiel, gedefinieerde centra, gates, incarnatiekruis
- **Gene Keys**: voeg toe — activeringssequentie, venussequentie, parelsequentie, schaduwpatronen
- **Birth Chart**: voeg toe — zon/maan/ascendant, planeten per huis, sterke aspecten, elementen
- Meer detail = rijker rapport. Minimaal is ook prima.
