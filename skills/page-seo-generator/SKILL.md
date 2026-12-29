---
name: page-seo-generator
description: Research and write product landing pages or free-tool pages from verified product facts and an approved page structure.
---

# SEO page production

Collect brand/domain, main keyword, market/language, product facts, actual feature destination, template and any approved TDK (title, description, keywords). Preserve approved wording. Never inherit another page’s deployment ID, credentials, canonical or product claims.

1. Research search intent and organic competitors using the requested search engine, market, language and result count (up to five when unspecified). Record query, country, language, date, organic positions and selection method. A generic search is not evidence of Google rankings in a specified country. Exclude ads and label any non-competitor results or replacements transparently; do not silently substitute handpicked competitors for the requested top results. If ranking evidence is unavailable, disclose the gap rather than claiming the requested research is complete.
2. Before proposing TDK, present competitor URLs and their actual `<title>`, `meta[name="description"]` and `meta[name="keywords"]` in one comparison table. Read page HTML or DOM; search-result titles, snippets, headings and Open Graph tags are not substitutes. Preserve the extracted text. Mark a missing tag as absent only after inspecting the page; mark blocked or uninspected tags as unverified, never invent keywords. Explain the useful patterns in competitors' wording, then derive original TDK from those patterns and verified facts about the user's product. Do not inherit competitors' feature or pricing claims. If required evidence is incomplete, label any draft provisional. Missing volume or difficulty is unknown, not zero. Offer distinct angles only if TDK is not already approved. Follow the user's approval workflow; do not ask again for decisions already made.
3. Choose the page type. Product/feature pages explain a capability: Hero → verified proof → demo → supported comparison → features → usage → reviews → FAQ → closing CTA. Utility pages foreground the working tool: tool → example result → explanation → instructions → interpretation → related product → reviews → FAQ → CTA. Adapt these defaults to the approved template; do not invent proof to fill a section.
4. Keep one structured content source for rendering and export. Reuse layout, not old facts. Each section has a separate job; avoid duplicating a result illustration as another wall of result cards. For page work that includes media, apply the illustration workflow below before rendering. Links must resolve to the actual feature or tool anchor. Apply the contextual internal-link rules below when adding SEO links.
5. Use truthful testimonials or clearly labeled demonstration content when authorized. Never add fabricated ratings or Review/AggregateRating schema. A static calculator preview must be labeled as such.
6. Check desktop and mobile, TDK parity, heading hierarchy, links, images, FAQ interactions, canonical and indexing intent. A public noindex review page is not production SEO readiness.

Deliver content source, rendered preview when requested, evidence/material sources and a report separating automated checks from editorial review. Keyword density, exact brand counts and fixed section counts are project preferences, not ranking guarantees. Publishing requires task authorization.

## Selecting a keyword for a new feature

When the user asks for keyword selection, start with the tool's actual input, result and next user action. Check whether an existing page already serves that intent. Compare candidate queries against both market-specific demand and the tasks supported by ranking pages. Record source, database, date, volume and difficulty when available. Distinguish a measured zero from missing data, and a page's total estimated traffic from a query's volume.

Separate competitors found through product similarity from verified organic rankings. A competitor's heading is evidence of wording, not of search demand. If the user requests one target, recommend one and explain the strongest rejected alternative. When a custom name is chosen, preserve it and describe the task in plain language. After launch, use page-filtered query data and actual conversions to prioritize changes to the title, examples or missing answers.

## Utility page content

- Match the hero and closing CTA to the working action. If the lookup lives in another tool, name the destination in the button or surrounding copy. Give the user the verified input, action and place to read the result. Make the closing primary CTA reach the working action directly when possible. Use pricing terms such as “free” only when verified for that action.
- Put a demo disclosure before illustrative values or immediately beside them. Keep periods, units and entity names consistent across the result, walkthrough and explanations. Distinguish estimated visits, unique visitors and other measures. Include relevant missing-data behavior without treating a gap as zero.
- Write interpretation examples so they work in place, including when the section is text-only. State the hypothetical store or situation, the period and inputs, then show the calculation or decision. If the example refers to a demo elsewhere, identify or link to that demo explicitly. Where the template has parallel cards, give them comparable copy depth and typography. Put each worked example in its matching card unless the selected structure calls for a separate section.
- For authorized demo reviews, show distinct roles or use cases. Give each quote a concrete situation, an action grounded in an available feature, and a plausible takeaway. Keep the demo disclosure visible and avoid implying a real endorsement or a measured business outcome.

## Illustrations as part of page production

When creating or revising a rendered page with media, read the project's current template and illustration preferences, then use [seo-image-generator](../seo-image-generator/SKILL.md) and its [product-feature illustration recipe](../seo-image-generator/references/product-feature-visuals.md). This is part of page production; the user need not name the illustration skill separately. TDK-only and copy-only tasks do not require generating images. If the companion skill is unavailable, disclose that limitation and preserve the approved media rather than inventing a new style.

Use the latest explicitly approved project example as the visual baseline. Reuse its composition method and rendering approach, not its unrelated products, data or claims. For an approved photo-led style, keep a large photographic subject, a subordinate interface panel, restrained borders/shadows and text scaled to the actual page slot. Preserve the page template outside the media slots. Keep brand-specific reference paths, exact type sizes and approval history in local project preferences, not this public skill.

Plan each slot's feature, focal subject and supporting UI together with the copy. Use editable SVG/HTML/CSS and separate original photos when that is the approved method. Keep images and their labels consistent with verified functionality; do not add decorative slogans or production captions. Inspect the complete page on desktop and mobile for repeated subjects, clipped source text, overly large or unreadable labels, wrapping, overflow and asset loading. Preserve and localize editable image text when producing locale variants.

## Contextual internal links

- Read the current project's local SEO/brand preferences before inserting links. Record required counts, exact anchor text, destination URLs and excluded regions in the content source; keep brand-specific names and domains in local supplements.
- Keep the hero description free of contextual SEO links. Place them naturally in later explanatory body sections, distributed across relevant passages. Do not change approved wording merely to insert links; hero CTA buttons are separate from the description.
- When the project specifies a three-plus-one pattern, add exactly three self-links whose anchor is the page's exact core keyword and whose destination is its own page URL, plus one homepage link whose anchor is the exact brand name. Do not count navigation, footer, buttons or illustration text toward these body-link totals.
- Use the actual page slug and locale route for self-links and the verified brand homepage for the brand link. Preserve the self-link requirement rather than substituting links to other feature pages. Do not make links bold merely for SEO.
- Honor the project's internal URL convention. When it requires root-relative anchors, use them for on-site navigation and CTAs while keeping canonical, hreflang and external URLs absolute. Check destination behavior on the preview host and production host where applicable.
- Verify the rendered output: no anchors in the hero description, exact body counts and anchor text, correct destinations, valid routes, and unchanged TDK/approved visible copy. If moving a link out of the hero, relocate it into later body copy instead of dropping it and breaking the required total.
