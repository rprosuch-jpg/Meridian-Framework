# ATLAS — SHADOWRUN SOURCE SWITCHBOARD
**Version:** v1.5 | CURRENT | 21 December 2026 *(inventory baseline: 1 October 2026; `.txt` conversion verified 26 November 2026)*
**Workspace path:** `Geminian Officer Exchange/Atlas/Active Sources/Atlas — Shadowrun Source Switchboard v1.5 — CURRENT.md`
**Owner:** Atlas — Shadowrun Lore Officer · **Mandatory startup locator for Rufus**
**Immediate predecessor:** `Atlas — Shadowrun Source Switchboard v1.4 — SUPERSEDED.md` (retained intact in `Atlas — Source Provenance/`).
**Release scope:** Adds one concise optional routing line in `Research Workflows & Evidence Labels` for on-demand local `sr5-search` CLI conceptual or multi-book lookup over `Shadowrun Books/*.txt` (zero default preload; hits carry `evidence_label: "UNVERIFIED_LOCATOR"` and require direct bounded `read_file` verification before assigning Switchboard evidence labels). Preserves all 17 `Subject Routing Index` and `Book Register` entries, printed page TOC anchors, light `.md` first-check discipline, and the **Hard Prohibition on Parsing `.pdf` Files** unchanged.

---

## OPERATING INSTRUCTIONS
Start with the downstream question, recipient, edition (SR5 default), and chronology.
1. **Check Light `.md` References First:** Before consulting any sourcebook, check whether `Shadowrun_baseline.md`, `Lexicon Switchboard`, `Seattle 2075 Unified Scene Reference`, or `Character_capability.md` already answers the question.
2. **NEVER Call `read_file` on `.pdf` Files:** Agents are **strictly forbidden** from calling `read_file` on any `.pdf` in `Shadowrun Books/` (even with `StartLine`/`EndLine`—Antigravity sends the entire PDF payload, causing 1.4M+ token HTTP 400 crashes and severe quota burn).
3. **Search `.txt` Extracts via `Select-String` + Bounded `read_file`:** Use the **Subject Routing Index** below to pick the relevant `.txt` file(s), locate exact lines with PowerShell `Select-String`, and read only narrow `StartLine`/`EndLine` slices (`≤ 400` lines per call, ideally `30–120` lines).
4. **Source Discipline:** A listed topic means *"look here,"* never *"the rules permit this."* Record printed page/section (from the `.txt` headers/TOC) when extracting, preserve source conflicts, and never convert a book's setting option into **Forge** character canon.

---

## SUBJECT ROUTING INDEX
- **Baseline tests, chargen, combat, Essence, magic, Matrix, rigging:** `shadowrunfiftheditioncorerulebook_V2.txt` first.
- **Qualities, alternative chargen, metavariants, Infected, contacts, lifestyles:** `runfaster.txt` (+ Core; `chromeflesh.txt` for augmentation qualities).
- **Cyberware, bioware, genetech, nanotech, drugs & manufacturers:** `chromeflesh.txt` (+ Core; `stolensouls.txt` for CFD crossover).
- **Firearms, melee weapons, armor, tactics, called shots:** `runandgun.txt` and `streetlethal.txt` (+ Core; `chromeflesh.txt` for implanted weapons).
- **Spells, rituals, spirits, traditions, adept ways & initiation:** `streetgrimoire.txt` (+ `forbiddenarcana.txt` for expanded options; Core baseline).
- **Matrix culture, hosts, hacking & technomancers:** `datatrails.txt` and `killcode.txt` (+ Core; `darkterrors.txt` only for specific threats).
- **Riggers, vehicles, drones, modifications & repair:** `rigger5.txt` (+ Core; `runandgun.txt` / `streetlethal.txt` for mounted weapons).
- **Critters, paranormal ecology & training:** `howlingshadows.txt` (+ Core).
- **Ork/troll society, Or'zet & metatype lived experience:** `completetrog.txt` (+ `runfaster.txt` for chargen).
- **Megacorporate structure, Big Ten & corporate culture:** `marketpanic.txt` (cross-check chronology).
- **Seattle districts, gangs, venues, security & run hooks:** `seattlesprawl.txt` (paired in open-authorship Work with `Shadowrun_baseline.md`).
- **CFD, extractions & Manhattan:** `stolensouls.txt` (+ `chromeflesh.txt` / `darkterrors.txt`).
- **Insect spirits, shedim, monads & occult threats:** `darkterrors.txt` (+ `streetgrimoire.txt`; isolate GM spoilers).
- **Denver scenario-specific NPCs/locations:** `serratededge.txt` (treat adventure outcomes as conditional, not automatic history).

---

## BOOK REGISTER AND PROFILES (`Shadowrun Books/`)
*Printed page anchors below are directional TOC locators; always verify exact passage on read. Never open the `.pdf` siblings.*

1. **SHADOWRUN FIFTH EDITION CORE RULEBOOK** — `Shadowrun Books/shadowrunfiftheditioncorerulebook_V2.txt`
   Baseline SR5 rules, attributes/skills, combat, Matrix, magic, rigging, gear, advancement, and Sixth World foundation. Check first for prerequisites and legality.
2. **RUN FASTER** — `Shadowrun Books/runfaster.txt`
   Sum-to-Ten (p62), point buy (p64), life modules (p65), metavariants/Infected (p88+), qualities, expanded contacts/lifestyles, runner codes, and social origins.
3. **CHROME FLESH** — `Shadowrun Books/chromeflesh.txt`
   Augmentation qualities/modules (p54), cyberware (p62), bioware (p94), nanotech/genetech (p130), drugs/chemicals (p168), compiled tables (p222), medical/augmentation industry, and Liminal bodies (pp87–89).
4. **RUN & GUN** — `Shadowrun Books/runandgun.txt`
   Melee/ranged weapons (p18+), armor (p56+), ammo/accessories, martial arts/tactics (p88+), and optional combat/called-shot rules (p106+).
5. **STREET LETHAL** — `Shadowrun Books/streetlethal.txt`
   Expanded melee/ranged arsenal (p10+), weapons manufacturers, and high-threat tactical combat material.
6. **STREET GRIMOIRE** — `Shadowrun Books/streetgrimoire.txt`
   Astral/background count (p24+), traditions (p38), magical societies (p54), spells (p102), rituals (p120), initiation/arts (p138), adept ways (p156; Warrior's Way p159), adept powers (p164+), and spirits/toxic/blood magic.
7. **FORBIDDEN ARCANA** — `Shadowrun Books/forbiddenarcana.txt`
   Magic mastery options (p30+) and specialized Awakened traditions/rules (verify compatibility with Core/Street Grimoire; not all options are universally permitted).
8. **DATA TRAILS** — `Shadowrun Books/datatrails.txt`
   Hacker options (p50), programs/forms (p54), Matrix hosts/grids/culture (p60, p82), and Matrix mastery (p166).
9. **KILL CODE** — `Shadowrun Books/killcode.txt`
   Expanded Matrix actions (p37), variant hosts (p42), Matrix gear/ammo (p48+), GOD/Matrix architecture, and technomancer specialization.
10. **RIGGER 5.0** — `Shadowrun Books/rigger5.txt`
    Repair, EW, swarms (pp29–31), rigger qualities/modules (pp33–34), vehicle/drone catalogs, and modification rules.
11. **HOWLING SHADOWS** — `Shadowrun Books/howlingshadows.txt`
    Mundane critters (p38+), paranormal critters (p52+), critter powers, ecology, and training/security use.
12. **THE COMPLETE TROG** — `Shadowrun Books/completetrog.txt`
    Ork/troll regional communities (p20+), corporate/employment life (p64+), notable figures/groups (p98+), and Or'zet glossary (p120).
13. **MARKET PANIC** — `Shadowrun Books/marketpanic.txt`
    Corporate Court and Big Ten profiles (e.g., Ares p38, Aztechnology p58), corporate culture, and megacorp rivalries.
14. **SEATTLE SPRAWL** — `Shadowrun Books/seattlesprawl.txt`
    District-by-district Seattle lore (Downtown p13, Bellevue p18, Tacoma p24, Everett p30, etc.), gangs, venues, security, and local hooks.
15. **STOLEN SOULS** — `Shadowrun Books/stolensouls.txt`
    Extraction techniques/gear, CFD-era developments, and Manhattan setting context.
16. **DARK TERRORS** — `Shadowrun Books/darkterrors.txt`
    Insect spirit variants (p21+), shedim (p48), CFD/monads (p82+), and major occult metaplot threats (spoiler-sensitive).
17. **DENVER: SERRATED EDGE** — `Shadowrun Books/serratededge.txt`
    Denver scenario scenes (pp10–48), aftermath (p50), and handouts (p58).

---

## RESEARCH WORKFLOWS & EVIDENCE LABELS
- **Augmented combatant:** Core → `chromeflesh.txt` → `runandgun.txt` / `streetlethal.txt` → `runfaster.txt` (+ `streetgrimoire.txt` if Awakened).
- **Adept / Magician:** Core → `streetgrimoire.txt` → `forbiddenarcana.txt` → `runfaster.txt`.
- **Matrix / Technomancer:** Core → `datatrails.txt` → `killcode.txt` (+ `chromeflesh.txt` for neural ware).
- **Rigger:** Core → `rigger5.txt` (+ weapon supplements for mounts).
- **Optional conceptual / multi-book lookup (`sr5-search`):** After checking light `.md` references first, specialists needing conceptual or multi-book lookup over `Shadowrun Books/*.txt` may optionally invoke the local on-demand `sr5-search` CLI (`sr5-search query "<q>" --json`, zero default preload); returned hits carry `evidence_label: "UNVERIFIED_LOCATOR"` and must still be verified by direct bounded `read_file` (`start_line..end_line`, ≤400 lines) before assigning any Switchboard evidence label (`SECTION-VERIFIED` / `RULE-VERIFIED` / `CONFLICT`).
- **Evidence Labels:** `INVENTORIED` · `TOC-VERIFIED` · `SECTION-VERIFIED` · `RULE-VERIFIED` · `CONFLICT` · `NOT PRESENT (bounded search)`. Never guess page numbers.
