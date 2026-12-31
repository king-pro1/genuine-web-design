# Genuine Website Archetypes (12 Proven Patterns)

Extracted from live `1440×900` inspections of 17 flagship websites across all
13 categories in `urls_database.txt`. Pick **one** primary archetype per project.

---

## 1. Obsidian Product Studio
- **Live reference:** `linear.app`
- **Best for:** Modern SaaS, productivity apps, developer workspaces, AI-assisted work tools.
- **Navigation:** Top announcement strip (optional contrast inversion, e.g., white banner meeting a rounded-top dark container) + sticky dark bar (`~8–9` items, vertical divider separating links from `Log in` / solid high-contrast pill `Sign up`).
- **Hero:** Left-aligned tight geometric H1 (`56–64px`, weight `500–600`, negative tracking), 2 compact CTAs left + optional quiet `"New | Feature ->"` pill right. Directly below: **interactive multi-tab product mockup** (visitors can click tabs directly in the landing frame).
- **Color & Surface:** Deep obsidian (`#08090A`), elevated charcoal (`#0F1012–#141517`), `rgba(255,255,255,0.08–0.12)` hairlines, `#F7F8F8` primary ink, `#8A8F98` muted, monochrome white CTA pill + subtle status dots.
- **Section rhythm:** Hero + interactive app frame -> monochrome customer logo row -> 4-pillar feature strip -> large 2-col bento showcases -> alternating customer quote cards -> developer/API/integrations strip -> 5-col footer.
- **Radius & Feel:** `12–16px` cards, `9999px` pills, zero heavy shadows; specular hairline edges create hardware-bezel crispness.

## 2. Blueprint Grid Enterprise
- **Live references:** `stripe.com`, `wiz.io`
- **Best for:** B2B infrastructure, enterprise fintech, cloud security platforms, API companies targeting both execs and engineers.
- **Navigation:** Crisp sticky white bar (`~76px`, `1px` bottom rule), logo left, `5–6` dropdown/link items center-left, `Sign in` + primary accent CTA right.
- **Hero:** Asymmetric left-aligned typography inside visible architectural `1px` grid lines (`stripe.com`) or 2-col split with inline work-email pill + custom technical line art (`wiz.io`). Optional live decimal metric eyebrow (`Global GDP running on Stripe...`) or subtle highlighter wash behind one keyword.
- **Color & Surface:** `#FFFFFF` primary canvas, cool ice/slate tint (`#F6F9FC` / `#F5F7FF`), crisp `#E6EBF1` grid lines, `#0A2540` / `#1E293B` ink, one electric brand accent (`#635BFF` blurple or `#0057FF` cobalt). Optional full-width deep navy (`#0A2540`) developer contrast band mid-page.
- **Section rhythm:** Hero + logo wall -> modular product grid with inline interactive UI/diagram cards -> KPI metric band -> expandable case-study accordions / industry tabs -> dark developer/API band -> editorial resources -> dense directory footer.
- **Radius & Feel:** `4–8px` sharp-ish buttons (`stripe.com`) or `16–24px` blueprint dot-grid diagram containers (`wiz.io`).

## 3. Warm Literary Editorial
- **Live reference:** `anthropic.com`
- **Best for:** AI research labs, think tanks, climate/policy orgs, premium B2B advisory, mission-driven products where authority beats hype.
- **Navigation:** Airy `84px` header with bordered pill links on the left, **centered brand wordmark**, and pill actions + search/menu right.
- **Hero:** Full-width typographic manifesto pairing **bold geometric sans + lighter literary serif inline inside the same H1 block**. Zero hero CTA buttons above the fold when trust/editorial weight is the priority; directly below sits one large rounded (`16px`) photographic or video showcase.
- **Color & Surface:** Warm alabaster/parchment (`#FAF9F5`), oatmeal/sand elevated cards (`#F0EEE6` / `#EBE8DF`), deep espresso footer/primary pills (`#141413`), warm low-alpha borders (`rgba(20,20,19,0.12–0.18)`), `#5E5D59` muted ink.
- **Section rhythm:** Centered-wordmark nav -> typographic mission statement -> full-width media showcase -> 3-col announcement cards with structured metadata/sub-links (`Model Details`, `System Card`) -> dark accordion directory footer.
- **Radius & Feel:** Tonal paper layering with zero drop shadows; pill controls contrast cleanly against `12–16px` media frames.

## 4. Technical Bento Dark
- **Live reference:** `supabase.com`
- **Best for:** Developer tools, databases, observability, CI/CD, API-first platforms, self-hostable SaaS.
- **Navigation:** Compact sticky `57px` header with `1px` bottom hairline, `6` links, **live GitHub star count**, dark outlined `Sign in`, solid emerald/accent primary button.
- **Hero:** Compact 2-col split (tight 2-line H1 + 2 buttons left; concise technical summary flush right) sitting directly above an **asymmetric 12-col bento grid**.
- **Color & Surface:** Matte dark charcoal (`#121212`), card surfaces (`#171717–#1C1C1C`), `#2E2E2E` hairlines, `#EDEDED` text, `#898989` muted, one crisp technical accent (`#3ECF8E` mint/emerald). Reserve a single high-chroma gradient card only as an intentional editorial outlier (e.g., featured case study).
- **Section rhythm:** Split hero -> 7-tile bento (each with **custom CAD/wireframe/terminal illustration**, never stock icons) -> monochrome logo grid -> interactive tabbed Studio/console preview -> framework starter strip -> security badges (`SOC2`, `HIPAA`, `ISO 27001`) -> 6-col footer + theme toggle.
- **Radius & Feel:** Utilitarian density, `12px` bento tiles, `12px` grid gutters, monospace CLI pills and realistic DB column labels (`int8`, `timestamptz`).

## 5. Swiss Dark Research Archive
- **Live reference:** `trailofbits.com`
- **Best for:** Security research firms, open-source labs, design/engineering studios with deep archives, technical consultancies, digital publications.
- **Navigation:** **Fixed `104px` left vertical rail** (brand stencil top, theme toggle, icon+label nav with `2px` left active indicator, bottom-pinned `Get in Touch` tile) paired with a top canvas utility strip (`HOME /` breadcrumb, `Search ⌘K`, live publication/audit counters).
- **Hero:** Bordered asymmetric 2-col split: crisp 4-word display H1 + 2-sentence archive summary + 3 small `4px`-radius rectangular buttons left; `"FEATURED RESEARCH"` card with blueprint schematic right.
- **Color & Surface:** Deep matte obsidian (`#111111`), graphite tiles (`#181818`), crisp `1px` grid borders (`#2A2A2A`), off-white ink (`#F2F2F2`), surgical signal red (`#E11D48` / `#EF4444`) strictly for tiny `■` section markers, active rail bar, and `FEATURED` tag.
- **Section rhythm:** `⌘K` stats bar -> split hero -> 6-col square services tile grid with pixel-grid icons -> asymmetric 2-col archive (chronological feed left; topics tag matrix, recent reports, talks, featured GitHub repo card with stars/forks right) -> minimal bordered legal footer.
- **Radius & Feel:** Zero pill bloat; tight `0–4px` radii snapped to a visible `1px` matrix; uppercase monospace for every date, tag, and counter.

## 6. Industrial Hardware / Systems CAD
- **Live reference:** `oxide.computer`
- **Best for:** Cloud/on-prem hardware, robotics, embedded systems, compilers, aerospace, deep-tech engineering blogs.
- **Navigation:** Single `60px` dark bar with monospace brand mark left, `6` centered uppercase monospace items, `2` monospace CTAs right (outlined dark + tinted accent border).
- **Hero:** Interactive tabbed `CLI | API | CONSOLE` terminal physically linked via an **angled PCB/schematic trace line** to a studio product/hardware photograph labeled `FIG. 1 ...` over a halftone dot-matrix gradient, anchored by a tight display H1 bottom-left.
- **Color & Surface:** Obsidian-slate canvas (`#080E10`), charcoal elevated panels (`#111719`), `#242D30` hairlines, `#F0F4F4` ink, phosphor/emerald green (`#48D597` / `#28C780`) accent.
- **Section rhythm:** Workbench hero -> logo marquee -> interactive UI cards -> **ASCII `#`-block comparison matrix** -> live-styled web console replica -> workload/telemetry cards -> interactive 3D/exploded hardware figure -> 5-col footer. On `/blog`: split featured card with `┌─` elbow date markers and generative pixel-matrix thumbnails.
- **Radius & Feel:** `2–4px` sharp precision, zero drop shadows, monospace datasheet discipline.

## 7. Anti-Hype Utility Fintech
- **Live reference:** `zerodha.com`
- **Best for:** High-trust brokerages, developer utilities, privacy-first SaaS, B2B/consumer tools where calm honesty outperforms hype.
- **Navigation:** Quiet sticky white bar (`~64.5px`, `1px` `#EEEEEE` bottom rule), logo left, `5–6` understated gray text links + hamburger right. No duplicate login/signup clutter.
- **Hero:** Centered **multi-product composite SVG/screenshot collage** above a calm, regular-weight H1 (`~32–36px`), 1-sentence plain-English subtitle, and **one** modest rectangular button (`3px` radius).
- **Color & Surface:** Pure `#FFFFFF` canvas, whisper-light `#FAFAFB` / `#FBFBFB` alternating strips, `#EEEEEE` hairlines, `#424242` charcoal headings/body, `#666666` / `#9B9B9B` secondary & statutory text, calm `#387ED1` blue primary links/CTA.
- **Section rhythm:** Hero -> 2-col trust pillars + ecosystem hub-and-spoke diagram -> developer API horizontal strip -> typographic pricing graphics (`₹0` / `₹20`) -> open education/docs links -> closing CTA -> 4-col footer + exhaustive statutory/regulatory disclosures.
- **Radius & Feel:** Virtually zero shadows, tiny `3px` button corners, generous `80–120px` section padding, zero popups/chat widgets/fake reviews.

## 8. Kinetic Color-Block Consumer Fintech
- **Live reference:** `wise.com`
- **Best for:** Consumer fintech, travel/payments apps, global challenger brands, high-clarity pricing/conversion products.
- **Navigation:** Sticky borderless `76px` header inheriting the vibrant hero canvas color; `3` segment links left, region/language + `Help` + `Log in` + dark contrasting `Sign up` pill right.
- **Hero:** Centered massive **uppercase condensed display H1**, concise 2-line subtitle, single dark pill CTA, and an oversized rounded (`24px`) lifestyle photo showing the real physical card + live phone screen peeking into the fold.
- **Color & Surface:** Full-bleed signature color block (`#9FE870` electric lime) paired with deep high-contrast brand dark (`#163300` forest green), alternating with pure `#FFFFFF` and warm stone (`#F2F5F7` / `#EDEFEC`), plus soft pastel aqua (`#BCEAE7`) circular trust badges.
- **Section rhythm:** Color-block hero -> 3-col regulatory/trust icon strip -> lifestyle feature split -> **full-bleed interactive calculator band** (live rate lock, exact fee breakdown, arrival day, bulk discount hint) -> security/licenses split -> alternating color-block review carousel -> country/flag grid with pill toggles -> stone-gray footer with localized legal disclosures.
- **Radius & Feel:** `20–24px` photo/card frames, `9999px` pills, flat color blocking with zero gradients or glassmorphism.

## 9. Atmospheric Dark-Light Hybrid
- **Live reference:** `mercury.com`
- **Best for:** Modern banking, treasury/finance ops, luxury B2B SaaS, flagship platform launches.
- **Navigation:** Sticky `72px` translucent dark bar, emblem + tracked wordmark left, `6` centered links, `Log in` + pill `Open account` right.
- **Hero:** Centered light-weight geometric display H1 over a full-bleed atmospheric horizon/light-beam canvas, inline email pill + primary CTA beside `"Launch demo"`, **visible `||` pause-motion toggle**, and a crisp bottom partner-bank/compliance disclaimer pill.
- **Color & Surface:** Deep matte slate-obsidian (`#0D0E15` / `#12131C`) alternating deliberately with a **mid-page `#FFFFFF` / `#F7F8FA` contrast band** before returning dark; `rgba(255,255,255,0.12)` rules; periwinkle-indigo (`#5367FF`) accent.
- **Section rhythm:** Atmospheric hero -> interactive 4-row product accordion paired with accounting-grade UI mockup (believable fractional cents like `$2,023,267.12`) -> crisp white contrast band (orbital wireframe + yield/fee accordion) -> customer marquee + numbered superscript footnotes (`¹`, `²`, `³`) -> business vs personal dark split -> 8-col footer + legal footnotes.
- **Radius & Feel:** Ultra-airy editorial pacing, `9999px` pills, `12–16px` cards, quiet authority.

## 10. High-Energy Founder SaaS (Stacking Drawers)
- **Live references:** `razorpay.com`, `flexport.com`
- **Best for:** Multi-product platforms, payments stacks, enterprise logistics/supply chain, operational B2B suites.
- **Navigation:** Top promo/ticker band (with pause button + currency/region chips) over either a product-dense sticky white bar (`razorpay.com`, `60px`) or stripped-back monochrome drawer bar (`flexport.com`, `124px` dual-tier).
- **Hero:** Either left-aligned 2-tone headline + real founder cutout portrait layered with frosted workflow status chips (`razorpay.com`), or full-bleed atmospheric video/photo with sharp `0px` email + CTA overlapping into a **live interactive OS dashboard preview** (`flexport.com`).
- **Color & Surface:** Ice-tinted light canvas (`#F4F8FF`) + `#FFFFFF` elevated sheets (`razorpay.com`) OR jet-black hero transitioning to crisp `#FFFFFF` proof sections using `oklch` indigo tokens (`flexport.com`).
- **Section rhythm:** Ticker + nav -> hero + logo marquee -> **sticky stacking product drawers** with sub-tabs (`razorpay.com`) or 5-row service accordion + video (`flexport.com`) -> industry switcher with merchant counts -> free utilities/calculators + compliance seals (`PCI DSS`, `ISO 27001`, `SOC`) + pinned regulator disclosure in footer.
- **Radius & Feel:** `4–12px` layered product sheets (`razorpay.com`) or brutalist `0px` corners + `Roboto Mono` `tabular-nums` (`flexport.com`).

## 11. Warm Tactile Edtech / Broadsheet Editorial
*(Two distinct warm/paper-first patterns — pick the one that fits reading vs learning.)*
- **11a. Warm Tactile Edtech (`brilliant.org`):**
  - **Best for:** Interactive learning, consumer productivity, creative tools, assessment platforms.
  - **Key traits:** Floating `55px` `9999px` white pill navbar (reveals `Get started` only after clearing hero) over warm stone (`#F7F5F0`), slab-serif display H1, tactile 3D bottom-lip primary pill CTA (`#22C55E`), accreditation seals (`kidSAFE`, `ACS WASC`), **7 perspective-fanned cards depicting real interactive problems**, and a segmented `Topic A | Topic B` toggle.
- **11b. Digital Broadsheet (`restofworld.org`):**
  - **Best for:** News, media, essays, research journalism, curated directories, developer blogs.
  - **Key traits:** `4px` full-width accent top bar (`#242EF7`), `120px` two-tier masthead where the **centered wordmark physically interrupts hairline category subnavs**, asymmetric 3-col hero (bordered `LATEST STORIES` wire with timestamps + audio icons left, wide lead photo+deck center, 2 stacked cards right), `0px` sharp imagery, and stark `#FFFFFF` / `#000000` ink with sans headline + serif deck + tracked uppercase meta.

## 12. Domain-Native Utility (Clinical / Catalog Retail / Open-Source)
*(Three specialized non-SaaS architectures that AI slop almost always gets wrong.)*
- **12a. Clinical Authority Portal (`my.clevelandclinic.org`):**
  - **Best for:** Hospitals, telehealth, biotech, insurance, public/civic institutions.
  - **Key traits:** 2-tier non-sticky utility + main header (`193px` with locations/phone/portal/search), full-bleed patient/hospital video hero with dark scrim + `|| Pause video` pill + 3 quiet underlined link CTAs, borderless 3×3 icon service grid with expand accordions, alternating 50/50 triage guidance splits, signature `32px × 4px` blue horizontal rule above major headings, contrasting heavy tight H1 vs light `300`-weight lead prose.
- **12b. Catalog Bento Retail (`ikea.com/us/en/`):**
  - **Best for:** E-commerce, marketplaces, multi-category retail, furniture/hardware/apparel catalogs.
  - **Key traits:** 3-band non-sticky header (`138px`: `#111111` store/ZIP/promo ticker bar + main logo/search/bag bar + **horizontally scrollable category chips with micro product cutouts**), asymmetric sale+2×2 room-photo bento hero, pill-tabbed product carousels with inline variant swatches + custom `2px` scroll progress track + superscript-cents red sale pricing + embedded editorial campaign tile.
- **12c. Pragmatic Open-Source Hub (`godotengine.org`):**
  - **Best for:** Game engines, OSS tools, frameworks, desktop apps, CLI/developer communities.
  - **Key traits:** Compact dark slate-navy header (`58px`) with subtle `♥ Donate` button, left-aligned hero with **two-tone split primary CTA (`Download Latest | 4.8`)** + direct inline links to older/experimental builds + showcase credit bottom-right, asymmetric release/news grid, explicit contributor cards (`Code / Document / Report`), and tiered sponsor logo wall (`Patron / Platinum / Gold / Silver`).
