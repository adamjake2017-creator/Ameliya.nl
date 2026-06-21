# Soul Reports — Process Documentation & Automation Roadmap

*Internal document for developer handoff*
*Last updated: June 2026*

---

## Overview

Soul Reports is a service that generates deeply personal, poetic reports for clients based on three esoteric profile systems: Human Design, Gene Keys, and Birth Chart (astrology). Reports are written by Claude AI in a warm, literary style and delivered as HTML/PDF. Each report consists of 11 sections and is personalised using both the profile data and a 5-question intake filled in by the client.

**Current state:** Manual workflow. One report takes approximately 30 minutes of human time.
**Target state:** Fully automated. Client pays, fills in one form, and receives their report by email within minutes.

---

## Current Process (Manual)

### Step 1 — Lead Generation
**Channel:** Instagram Story or DM

A Story is posted with a hook text. When someone responds, a warm DM is sent explaining what a Soul Report is and inviting them to participate.

**Time:** 5 minutes

---

### Step 2 — Collect Birth Data
Once the client says yes, two messages are sent:

**Message 1** asks for:
- Date of birth
- Time of birth (as exact as possible — advise checking birth certificate)
- Place of birth (city and country)

**Time:** Waiting on client response

---

### Step 3 — Intake Questions
**Message 2** contains 5 personalisation questions:

1. What is the biggest challenge or question you are carrying right now?
2. In which area of life do you feel most lost or searching? (love / work / money / confidence / health / freedom)
3. What do you want this report to give you? (clarity / direction / permission / recognition / courage)
4. Is there something about you that you have never been able to explain to others, but that you simply know deep inside?
5. What does your life look like in three years if everything goes the way you hope?

These answers are the most important personalisation input. They directly shape which sections go deeper, what emotional tone is used, and what the closing section ("Your Highest Potential") reflects back to the client.

**Time:** Waiting on client response

---

### Step 4 — Generate the Three Profiles
Manually visit three external websites with the client's birth data:

| Profile | Website | Data extracted |
|---|---|---|
| Human Design | myhumandesign.com | Type, Authority, Profile, Definition, Incarnation Cross, Environment, Digestion, Strongest Sense |
| Gene Keys | genekeys.com/free-profile/ | Activation, Venus, Pearl sequences — Shadow / Gift / Siddhi per key |
| Birth Chart | astro.cafeastrology.com | Sun, Moon, Ascendant, all planets by sign and house, key aspects |

Each profile is downloaded as a PDF.

**Time:** 10–15 minutes

---

### Step 5 — Set Up File Structure
Create a folder for the client:

```
soul-reports/
  input/
    [ClientName]/
      human_design.pdf
      gene_keys.pdf
      birth_chart.pdf
      intake.md         ← copy of template with client's answers filled in
```

**Time:** 5 minutes

---

### Step 6 — Generate Report
In Claude Code, type:

> "Generate a report for [Name]"

Claude reads all four files and writes the full report following the rules in `CLAUDE.md`. Output is automatically saved as:
- `output/[name]_rapport.md`
- `output/[name]_rapport.html`

**Time:** 3–5 minutes

---

### Step 7 — Quality Check
Open the HTML file in a browser and verify:
- Client name is correctly used throughout
- Intake answers are audibly woven into the text
- Opening sentence of each section lands immediately
- No technical terms, bullet points, or dashes in the report text
- The "Highest Potential" section reflects the client's own dream back to them

**Time:** 5 minutes

---

### Step 8 — Delivery
Send the report to the client via the agreed channel:
- Send the HTML file as an attachment (client opens in browser)
- Export to PDF via browser (File > Print > Save as PDF)
- Optional: paste HTML into claude.ai as an artifact and share the link

Follow-up message after delivery:
> "Your report is ready. Take your time with it. If something resonates especially deeply, I would love to hear what it was."

**Time:** 5 minutes

---

### Current Time Investment Per Client

| Step | Time |
|---|---|
| DM outreach | 5 min |
| Fetch 3 profiles (3 websites) | 10–15 min |
| Folder setup + intake entry | 5 min |
| Report generation | 3–5 min |
| Quality check | 5 min |
| Delivery | 5 min |
| **Total per client** | **~30–40 minutes** |

---

## Report Structure

Each report always contains these 11 sections in this order:

| # | Section | Purpose |
|---|---|---|
| A | The Great Portrait | Core identity, energy, essence. Minimum 400 words. |
| B | Your Shadows & Inner Demons | Wound patterns and shadow energies, named with compassion. |
| C | Freedom vs. Roots | The defining inner tension of this person's life. |
| D | Love & Relationships | How they give and receive love, what they need in a partner. |
| E | Work, Business & Life Purpose | Their unique contribution and ideal work environment. |
| F | Power, Reputation & Legacy | The longer arc of their life, their public authority. |
| G | Money & Abundance | How prosperity flows for them specifically. |
| H | Body's Wisdom & Intuition | How their body communicates, their physical design. |
| I | The Ideal Living Environment | Where they thrive physically and energetically. |
| J | The Circle of Friends | What their ideal social ecosystem looks like. |
| K | Your Highest Potential | The closing gift — who they are at their fullest. |

Writing rules are stored in `CLAUDE.md`. Key constraints:
- English as default language
- Rumi-style: poetic, warm, direct address ("you")
- No technical terms (no "Gate 13", "conjunct", "Line 6", etc.)
- No bullet points in report text
- No em dashes or sentence-level dashes
- No disclaimers or coaching tone
- Client is addressed by first name at least once per section

---

## Automation Roadmap

Below is a prioritised list of automations and improvements. Each is marked with effort level and business impact.

---

### Priority 1 — Core Automation (Build First)

#### 1A. Web Form (replaces manual DM collection)
**What:** A single form on the website that collects birth date, birth time, birth place, and the 5 intake questions in one flow.
**Tool suggestions:** Tally.so, Typeform, or custom-built with React/Next.js
**Trigger:** On form submission, send data to the automation pipeline
**Impact:** Eliminates Step 2 and Step 3 entirely

#### 1B. Payment Integration
**What:** Stripe checkout linked to the form. Client pays before the report is generated.
**Implementation:** Stripe Payment Links (no-code) or Stripe Checkout API (custom)
**Flow:** Form submission → Stripe payment → webhook triggers report generation
**Impact:** Eliminates manual payment handling

#### 1C. Automated Profile Calculation (replaces 3 external websites)
**What:** Instead of visiting three websites manually, calculate Human Design, Gene Keys, and Birth Chart directly from the birth data using open-source libraries.
**Why this is better than scraping:** More reliable, faster, no dependency on third-party sites changing their layout, no scraping ToS issues.
**Libraries to evaluate:**
- Birth Chart: Swiss Ephemeris (pyswisseph) — industry standard, highly accurate
- Human Design: Open-source HD calculation libraries (Python/JavaScript available)
- Gene Keys: Derived from HD gates — can be calculated from the same data
**Input required:** Date, time, and place of birth
**Output:** Structured profile data in JSON or text format
**Impact:** Eliminates Step 4 entirely. This is the single biggest time saver.

#### 1D. Claude API Integration
**What:** Replace manual Claude Code prompting with direct Claude API calls.
**Implementation:** Python or Node.js script that:
1. Takes the profile data + intake answers as input
2. Reads the writing rules from `CLAUDE.md` as the system prompt
3. Calls the Claude API (model: claude-sonnet-4-6 or claude-opus-4-8)
4. Returns the completed report as text
5. Renders the HTML using the report template
**Impact:** Eliminates Step 5, 6, and 7 from the manual process

#### 1E. Automated Email Delivery
**What:** Send the completed report directly to the client's email.
**Tool suggestions:** Resend (recommended for HTML emails), SendGrid, or Brevo
**Email contains:** Beautiful HTML version of the report as the email body, plus PDF attachment
**Impact:** Eliminates Step 8

---

### Priority 2 — Growth Features (Build Second)

#### 2A. Free Teaser Report
**What:** A 1-page mini report generated instantly after the client enters only their birth data (no payment required, no intake). Acts as a lead magnet.
**Content:** 3 paragraphs — one about their core energy, one about their greatest strength, one about their most significant pattern. Ends with a CTA to purchase the full 11-section report.
**Flow:** Free form → instant teaser by email → follow-up sequence → purchase link
**Impact:** Top-of-funnel growth, viral sharing potential

#### 2B. Post-Delivery Email Sequence
**What:** 5 automated emails over 5 days after report delivery, each deepening one theme from the report.
**Personalisation:** The sequence references the client's specific intake answers and report content.
**Tool:** Any email automation platform (Brevo, Mailchimp, ConvertKit)
**Impact:** Increases retention, builds relationship, creates upsell opportunities

#### 2C. Shareable Soul Card
**What:** A visually branded one-line card generated alongside the report. Example: "Marieta — She who carries fire and water in the same body."
**Format:** PNG image, optimised for Instagram Stories
**Generation:** Claude API generates the line, image is rendered via a simple canvas/HTML-to-image tool
**Impact:** Viral loop — clients share on social media, driving organic traffic

#### 2D. Referral System
**What:** After receiving their report, each client gets a unique referral link. They receive a discount on their next purchase for every successful referral.
**Implementation:** Can be handled via Rewardful or a custom referral code system
**Impact:** Passive growth without ad spend

---

### Priority 3 — Upsell Products (Build Third)

#### 3A. Relationship Compatibility Report
**What:** Two clients' profiles compared side by side. What works, what clashes, how to navigate each other.
**Input:** Two sets of birth data + optional intake from both people
**Impact:** Highest-value upsell. People buy it for themselves and immediately for their partner.

#### 3B. Year Ahead Section (Add-on)
**What:** A section added to the full report covering active cycles for the coming 12 months based on Gene Keys timing and planetary transits.
**Impact:** Makes the report time-sensitive and creates reason for annual repurchase.

#### 3C. Living Almanac (Subscription)
**What:** Quarterly mini-report for existing clients. What is active in your profile this season, what to focus on, what to release.
**Pricing:** Monthly or quarterly subscription
**Impact:** Recurring revenue

---

## Proposed Automated Flow (End State)

```
Client finds us on Instagram / website
          ↓
Fills in ONE form:
  - Name
  - Date, time, place of birth
  - 5 intake questions
  - Email address
          ↓
Stripe payment (full report) or skip (free teaser)
          ↓
Backend receives webhook
          ↓
Profile calculator runs:
  - Human Design profile generated
  - Gene Keys profile generated
  - Birth Chart generated
          ↓
Claude API called with:
  - All profile data
  - Intake answers
  - Writing rules from CLAUDE.md
          ↓
Report rendered as HTML + PDF
          ↓
Automated email sent to client (within 5 minutes of payment)
          ↓
5-day follow-up email sequence begins
          ↓
Referral link included in final email
```

---

## Tech Stack Recommendation

| Component | Recommended Tool | Notes |
|---|---|---|
| Frontend / Website | Framer or Next.js | Framer for fast launch, Next.js for full control |
| Form | Tally.so (quick) or custom | Custom form integrates more cleanly |
| Payment | Stripe | Standard, reliable, handles EU tax |
| Automation (no-code phase) | Make.com | Connects form → Claude API → email |
| Automation (scaled phase) | Python/Node.js backend | Full control, lower cost at volume |
| Birth Chart calculation | Swiss Ephemeris (pyswisseph) | Industry standard |
| Human Design calculation | HD open-source library | Evaluate available Python/JS options |
| Claude API | Anthropic API | Model: claude-sonnet-4-6 |
| Email delivery | Resend | Best HTML email rendering |
| Database | Supabase or Airtable | Store client profiles for follow-up |
| PDF generation | Puppeteer or WeasyPrint | HTML to PDF |

---

## Files in This Project

| File | Purpose |
|---|---|
| `CLAUDE.md` | All writing rules — system prompt source for the API |
| `input/_template/intake.md` | Intake form template copied per client |
| `input/[Name]/` | Client folder with 3 PDFs + intake |
| `output/[name]_rapport.md` | Text version of report |
| `output/[name]_rapport.html` | Visual version of report |
| `PROCESS.md` | This document |

---

## Questions for the Developer

1. What is your preferred stack for the backend (Python, Node.js, other)?
2. Do you have experience with Swiss Ephemeris or any Human Design calculation libraries?
3. Should we start with Make.com for a fast no-code MVP, or build a custom backend from the start?
4. What is the target timeline for the first live version?
5. Do we need multi-language support from day one (English + Dutch), or English only for the MVP?

---

*For questions about the report content and writing rules, see `CLAUDE.md`.*
*For the full report example, see `output/kristina_rapport.html` and `output/marieta_rapport.html`.*