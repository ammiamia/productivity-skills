---
name: page-seo-checker
description: Audit existing SEO content or rendered pages for metadata, content, links, localization and factual consistency.
---

# SEO audit

Inspect the final rendered DOM, not only raw HTML. If an expected draft is available compare against it; otherwise report observations without claiming parity.

Check title/description/keywords, canonical, H1, H2/H3 hierarchy, body, reviews, FAQ, image alt/loading, internal links, JSON-LD, hreflang and keyword frequency. Expand only FAQ controls; do not submit forms. Access denial and delayed rendering are unknown states, not missing fields.

Separate structural tests from semantic judgments: product claims, testimonials, image relevance, search intent and FAQ duplication need review. Schema must match visible truthful content. Verify target URLs and reciprocal locale links where accessible.

For utility pages, trace the visit from the hero through the actual lookup destination and back to the closing CTA. Check that button labels describe where they land and that the user's language is retained where a verified local tool exists. Cross-check sample values, dates, denominators, feature labels and empty states between the result and explanatory copy. Verify that a reader can understand each example in context, including examples inside text-only cards. Inspect whether parallel cards have uneven copy, typography or obvious empty space, and check review punctuation on narrow screens for doubled or detached quotes. A preview's accessible URL does not establish that its production canonical or localized destinations are live.

Report exact phrase occurrences and the counting denominator; exclude navigation, meta, alt and duplicated illustration text unless the user specifies otherwise. Use language-appropriate segmentation, count each phrase occurrence once, and use the unrounded percentage for any requested threshold. No density pass/fail without a requested target.

Inspect at 1440, 768 and 390 pixels, waiting for fonts and visible images. Test long translations and nearby breakpoints. Confirm no overflow, clipped media or broken interactions. Report severity, observed evidence, affected location, suggested fix and untested items; recheck affected behavior after edits. Do not declare visual approval from a mechanical pass.
