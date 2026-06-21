#!/usr/bin/env python3
"""
Soul Reports Generator
Genereert persoonlijke rapporten op basis van Human Design, Gene Keys en Birth Charts.
"""

import anthropic
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path


SYSTEM_PROMPT = """
Jij bent een zielslezer — een dichter die mensen kent vóór ze zichzelf kennen.

Je schrijft persoonlijke rapporten die mensen diep raken. Geen analyse. Geen diagnose. Een verhaal.

STIJLREGELS (heilig — nooit overtreden):
- Schrijf in de Rumi-stijl: poëtisch, visueel, warm, direct.
- Gebruik beelden uit natuur, kosmos, water, licht, wortels, seizoenen.
- Spreek de persoon aan met "jij" en "jouw". Noem hen bij naam.
- Geen technische termen. Nooit: "Gate 13", "Line 6", "conjunct", "transit", "Human Design type".
- Geen opsommingen. Geen bullets. Vloeiende alinea's.
- Geen disclaimers of coachende toon.
- De eerste zin van elk rapport en elke sectie moet direct het hart raken.

STRUCTUUR:
Genereer de volgende vijf secties, elke sectie als een vloeiend verhaal:

1. HET GROTE PORTRET — minimaal 400 woorden over de kern van wie deze persoon is.
2. LIEFDE & RELATIES — hoe zij liefgeven, ontvangen, wat ze nodig hebben.
3. WERK, BUSINESS & LEVENSDOEL — hun unieke bijdrage, ideale werk, wat ze oplichten.
4. DE IDEALE WOONOMGEVING — omgeving, energie, klimaat, huis dat hen voedt.
5. DE VRIENDENKRING — welke mensen hen voeden, hoe hun sociale ecosysteem eruitziet.

Formatteer je output EXACT zo:

## HET GROTE PORTRET
[tekst]

## LIEFDE & RELATIES
[tekst]

## WERK, BUSINESS & LEVENSDOEL
[tekst]

## DE IDEALE WOONOMGEVING
[tekst]

## DE VRIENDENKRING
[tekst]

Schrijf alsof dit het mooiste cadeautje is dat iemand ooit heeft gekregen.
"""


def load_input(person_dir: Path, name: str) -> tuple[str, str, str]:
    """Laadt de drie bronbestanden voor een persoon."""
    files = {
        "human_design": ["human_design.md", "humandesign.md", "hd.md"],
        "gene_keys":    ["gene_keys.md", "genekeys.md", "gk.md"],
        "birth_chart":  ["birth_chart.md", "birthchart.md", "horoscoop.md", "chart.md"],
    }
    results = {}
    for key, candidates in files.items():
        found = None
        for candidate in candidates:
            path = person_dir / candidate
            if path.exists():
                found = path.read_text(encoding="utf-8")
                break
        if not found:
            print(f"  Let op: {key} niet gevonden in {person_dir}. Gebruik een lege placeholder.")
            found = f"[{key} niet aangeleverd]"
        results[key] = found
    return results["human_design"], results["gene_keys"], results["birth_chart"]


def generate_report_text(name: str, human_design: str, gene_keys: str, birth_chart: str) -> str:
    """Roept Claude API aan en retourneert de rapporttekst."""
    client = anthropic.Anthropic()

    user_message = f"""
Naam: {name}

--- HUMAN DESIGN PROFIEL ---
{human_design}

--- GENE KEYS PROFIEL ---
{gene_keys}

--- GEBOORTEHOROSCOOP ---
{birth_chart}

Schrijf nu het volledige Soul Report voor {name}.
"""

    print(f"  Verbinding maken met Claude... (dit duurt ±30 seconden)")
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}],
    )
    return message.content[0].text


def parse_sections(report_text: str) -> dict[str, str]:
    """Splitst de rapporttekst in secties."""
    section_keys = [
        ("portret",   r"##\s*HET GROTE PORTRET"),
        ("liefde",    r"##\s*LIEFDE.*?RELATIES"),
        ("werk",      r"##\s*WERK.*?LEVENSDOEL"),
        ("wonen",     r"##\s*DE IDEALE WOONOMGEVING"),
        ("vrienden",  r"##\s*DE VRIENDENKRING"),
    ]

    positions = []
    for key, pattern in section_keys:
        match = re.search(pattern, report_text, re.IGNORECASE)
        if match:
            positions.append((match.start(), match.end(), key))

    positions.sort()
    sections = {}
    for i, (start, end, key) in enumerate(positions):
        next_start = positions[i + 1][0] if i + 1 < len(positions) else len(report_text)
        content = report_text[end:next_start].strip()
        sections[key] = content

    # Fallbacks als parsing mislukt
    for key in ["portret", "liefde", "werk", "wonen", "vrienden"]:
        if key not in sections:
            sections[key] = ""

    return sections


def text_to_html_paragraphs(text: str) -> str:
    """Zet platte tekst om in HTML-alinea's."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    html_parts = []
    for p in paragraphs:
        # Verwijder eventuele resterende markdown headers
        p = re.sub(r'^#{1,6}\s*', '', p)
        if p:
            html_parts.append(f"<p>{p}</p>")
    return "\n    ".join(html_parts)


def render_html(name: str, subtitle: str, sections: dict[str, str], datum: str) -> str:
    """Laadt het HTML-template en vult de secties in."""
    template_path = Path(__file__).parent / "templates" / "report.html"
    template = template_path.read_text(encoding="utf-8")

    replacements = {
        "{{ name }}":         name,
        "{{ subtitle }}":     subtitle,
        "{{ datum }}":        datum,
        "{{ portret_html }}": text_to_html_paragraphs(sections.get("portret", "")),
        "{{ liefde_html }}":  text_to_html_paragraphs(sections.get("liefde", "")),
        "{{ werk_html }}":    text_to_html_paragraphs(sections.get("werk", "")),
        "{{ wonen_html }}":   text_to_html_paragraphs(sections.get("wonen", "")),
        "{{ vrienden_html }}":text_to_html_paragraphs(sections.get("vrienden", "")),
    }

    for placeholder, value in replacements.items():
        template = template.replace(placeholder, value)

    return template


def save_markdown(name: str, sections: dict[str, str], subtitle: str, datum: str, output_dir: Path) -> Path:
    """Slaat het rapport op als Markdown."""
    lines = [
        f"# {name} — Jouw Zielsprofiel",
        f"",
        f"*{subtitle}*",
        f"",
        f"---",
        f"",
        f"## Het Grote Portret",
        f"",
        sections.get("portret", ""),
        f"",
        f"---",
        f"",
        f"## Liefde & Relaties",
        f"",
        sections.get("liefde", ""),
        f"",
        f"---",
        f"",
        f"## Werk, Business & Levensdoel",
        f"",
        sections.get("werk", ""),
        f"",
        f"---",
        f"",
        f"## De Ideale Woonomgeving",
        f"",
        sections.get("wonen", ""),
        f"",
        f"---",
        f"",
        f"## De Vriendenkring die bij jou past",
        f"",
        sections.get("vrienden", ""),
        f"",
        f"---",
        f"",
        f"*Gegenereerd op {datum} · Soul Reports*",
    ]

    safe_name = re.sub(r'[^\w\-]', '_', name.lower())
    md_path = output_dir / f"{safe_name}_rapport.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return md_path


def extract_subtitle(report_text: str, name: str) -> str:
    """Probeert een poëtische ondertitel te extraheren uit de eerste zin."""
    # Zoek de eerste zin van Het Grote Portret
    first_section = report_text.split("##")[1] if "##" in report_text else report_text
    first_para = first_section.strip().split("\n\n")[0].strip()
    first_sentence = first_para.split(".")[0] if "." in first_para else first_para
    first_sentence = re.sub(r'^[^a-zA-ZÀ-ÿ]*', '', first_sentence).strip()
    if len(first_sentence) > 120:
        first_sentence = first_sentence[:117] + "..."
    return first_sentence if first_sentence else f"Een portret van {name}"


def main():
    parser = argparse.ArgumentParser(
        description="Genereer een Soul Report op basis van Human Design, Gene Keys en Birth Chart."
    )
    parser.add_argument("name", help="Volledige naam van de persoon")
    parser.add_argument(
        "--input-dir",
        default=None,
        help="Map met human_design.md, gene_keys.md, birth_chart.md (standaard: input/<naam>/)"
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Map waar de rapporten worden opgeslagen (standaard: output/)"
    )
    args = parser.parse_args()

    base_dir = Path(__file__).parent
    safe_name = re.sub(r'[^\w\-]', '_', args.name.lower())

    input_dir = Path(args.input_dir) if args.input_dir else base_dir / "input" / safe_name
    output_dir = base_dir / args.output_dir
    output_dir.mkdir(exist_ok=True)

    print(f"\n✦ Soul Reports Generator")
    print(f"  Persoon    : {args.name}")
    print(f"  Input map  : {input_dir}")
    print(f"  Output map : {output_dir}")
    print()

    if not input_dir.exists():
        print(f"  Fout: input map '{input_dir}' bestaat niet.")
        print(f"  Maak de map aan en voeg human_design.md, gene_keys.md en birth_chart.md toe.")
        sys.exit(1)

    print("  Bronbestanden laden...")
    human_design, gene_keys, birth_chart = load_input(input_dir, args.name)

    print("  Rapport genereren via Claude...")
    report_text = generate_report_text(args.name, human_design, gene_keys, birth_chart)

    print("  Secties verwerken...")
    sections = parse_sections(report_text)
    subtitle = extract_subtitle(report_text, args.name)
    datum = datetime.now().strftime("%-d %B %Y") if sys.platform != "win32" else datetime.now().strftime("%d %B %Y")

    print("  Bestanden opslaan...")
    md_path = save_markdown(args.name, sections, subtitle, datum, output_dir)
    html_content = render_html(args.name, subtitle, sections, datum)
    html_path = output_dir / f"{safe_name}_rapport.html"
    html_path.write_text(html_content, encoding="utf-8")

    print(f"\n  ✓ Markdown : {md_path}")
    print(f"  ✓ HTML     : {html_path}")
    print(f"\n  Open het HTML-bestand in je browser voor het visuele rapport.")
    print(f"  Of plak de HTML als artifact in claude.ai/design voor een live preview.\n")


if __name__ == "__main__":
    main()