# Product / feature illustration recipe

Use for landing-page media composed from product photography and editable UI. This is a reusable option, not a mandate to restyle every brand. Existing page layout, spacing, typography, buttons and media aspect ratios stay intact unless a redesign is requested. Change the contents of the media slots.

## Plan the visual roles

Before rendering, map each slot to its feature, focal subject, supporting interface, source asset, effective source pixels and display dimensions. Inspect all illustrations together to catch repetitions. Different crops of the same recognizable product still count as the same subject.

| Slot | Composition | Asset choice |
| --- | --- | --- |
| Hero | A large relevant product/creative with one overlapping data panel and a compact action or saved state | Strongest sharp asset, rather than a small store table or full-page screenshot |
| Before / After | Same subject at comparable scale: scattered tabs/notes versus one organized panel with relevant context | One intentionally repeated subject, preferably different from the hero |
| Analytics | Readable key values and a meaningful chart | Data-led; no decorative product photo needed |
| Ad-to-product discovery | Ad creative and related store/product panel | A different creative or product; keep the actual relationship correct |
| Product details | Product photo with price/options/stock or other verified fields | A distinct product subject where available |
| Saved workspace | Category navigation and saved-item rows, counts or detail access | Interface-led; avoid repeating every earlier product thumbnail |

These are choices, not required sections. Do not add features to make the recipe fit. A coherent Before / After comparison needs changes in arrangement and context, not only two background colors. Preserve the real workflow in original screenshots and walkthroughs rather than altering evidence solely to eliminate repetition.

## Light canvas and clear hierarchy

For an approved light UI composition, start with a neutral cool-gray canvas, white rounded panels, dark text, subtle borders and restrained shadows. Use brand color locally for selected states, actions, chart lines and important badges. Optional light tints can differentiate slots without turning every image into a different theme.

Practical starting values for a 600 × 337.5 SVG viewBox (16:9):

- Canvas gradient around `#f0f2f5` to `#e4e9ef`; panels `#ffffff`; borders around `#d6dde2`.
- Card radii about 12–18 units, external breathing room about 24–40 units.
- A soft shadow around 5 units vertical offset, 5 units blur, 0.10 opacity; verify it at final rendered size.
- Hero: primary product panel around half the image width, one overlapping data panel around two-fifths, and one compact state beneath it. Keep the product visible rather than hiding it behind metrics.

Treat these as adjustable starting values. Avoid making a washed-out image darker by covering its entire background in saturated green or adding heavy shadows. Improve foreground contrast, image quality, focal size and spacing first. Keep one clear focal point and subordinate supporting detail.

Use SVG/HTML/CSS for sharp interface text and charts, embedding original raster photos as needed. Do not flatten the entire UI into a low-resolution bitmap. Give SVG gradients, masks and filters unique IDs per illustration. Keep figures responsive; simplify or reflow details if labels become unreadable on mobile.

### Photo-led compositions and restrained detail

When the approved reference is photo-led, let a large, sharp product or lifestyle photograph carry the color and focal interest. Use a smaller supporting interface panel to explain the action or result. Vary compositions by function rather than repeating the same tilted-card collage. For requests for a more refined finish, first reduce competing elements: thick white photo edges, pronounced tilt, heavy shadows, repeated checkmarks and floating brand strips. Keep meaningful interface states.

Size embedded text against the final page slot, not the SVG export dimensions. A supporting panel should not visually compete with the adjacent section heading or the product subject. As an optional starting point for a 600-unit-wide composition displayed around 540 CSS pixels, try a 20-unit panel heading, 18-unit body, 17-unit secondary label and 24-unit body baseline spacing. These are reference values, not fixed brand rules. Check mobile readability separately; simplify or reflow the panel if proportional scaling makes important text too small. Inspect the rendered result after changing type size, including line breaks, padding and overflow.

Prefer clean original photos without baked-in promotional slogans. Inspect the actual crop: do not leave clipped words, partial captions or awkward subject cuts. If cropping cannot preserve a clean subject at sufficient resolution, replace the source rather than hiding the problem under UI panels.

## Text and product facts

Inside the image, retain useful interface content: product/store names, metric labels, estimated-value qualifiers, prices, category labels, buttons and saved states. Let the surrounding section heading explain the feature. Do not add top slogans or bottom production captions such as “Illustrative layout” or “supplied product data” as decoration.

Record provenance and illustration status in a source manifest. Keep any necessary viewer disclosure nearby in page copy; removing production notes must not turn invented data into apparent evidence. Preserve estimate labels and the actual direction of a chart. If a subject changes, update its associated store, domain, values and product fields together. Never transfer one store's figures onto another product's store.

## Source resolution before placement

Measure the pixels available in the actual crop, not just the dimensions of the enclosing screenshot. A 70-pixel product tile inside a 1920-pixel screenshot is still only a 70-pixel source.

For raster content, target at least the rendered CSS dimensions multiplied by the intended device pixel ratio (normally inspect at 2×). For example, a 180 CSS-pixel product displayed at 2× needs roughly 360 usable source pixels in that dimension. Verify both dimensions after cropping. Large original product images around 1000 pixels or more often provide sufficient headroom, but inspect the image itself: dimensions alone cannot prove sharpness.

Prefer user-provided original assets or the corresponding public product page/CDN original where accessible and appropriate to use. Confirm product identity, source URL and original dimensions. Do not copy unrelated competitor branding, data or imagery merely to fill a slot. If a source cannot be accessed, disclose the gap rather than claiming it was inspected. Retain locally available source assets for reproducible builds; avoid depending on expiring remote image URLs.

When embedding raster assets in SVG, detect the actual image format from the file bytes and use the matching data-URI MIME type; filenames and URL extensions may be misleading. Render the composed SVG to verify the embedded photo appears: valid SVG markup and a successfully loaded outer image do not prove its embedded raster decoded.

If the original cannot be obtained, use another suitable sharp asset, reduce the displayed size, or choose an interface-led composition. Upscaling, CSS sharpening and a larger screenshot export cannot recover missing product detail. Generated substitutes must not masquerade as the real product.

## Final inspection and delivery

- Inspect a contact sheet for repeated subjects, inconsistent colors and equal-weight compositions.
- Inspect the images in their actual page slots on desktop and mobile, including a 2× pixel-density hero capture when raster detail matters. Check native-size sharpness, crop edges, legible labels, overlaps and loading.
- Check rendered image text for stray slogans/production annotations, and confirm Before / After continuity and matching data.
- Deliver editable source, assets, alt text, slot mapping, original dimensions and source URLs. Keep brand-specific examples, screenshots and private project paths outside the public skill.
