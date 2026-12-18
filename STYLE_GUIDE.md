# Smart Rosary wallpaper guide for contributors and image models

Start with the [catalog](manifest.json), [categories](categories.json) and [originals index](Originals/index.json). Pick an existing pair in the same category as a visual reference. Read the [source conventions](Originals/README.md) before making a new export.

## Art direction

- Build one contemplative scene with a recognizable silhouette, deep Marian blues, warm ivory light and restrained gold. Keep the horizon, scale and light consistent across the pair. Fill the canvas edge to edge. Leave out frames, captions, interface elements and watermarks.
- For the painting, use soft atmospheric depth, natural anatomy and subtle texture. For the graphic version, preserve the poses, horizon and landmarks with clean contours, flat planes and a few graduated shadows. Check that the gesture still reads at 240 pixels.
- Verify clothing, symbols, inscriptions, religious status and local architecture against reliable references. Use fine gold halos for Jesus, Mary and canonized saints. Leave beatified people without a halo in this series. Treat martyrdom with dignity. Show prayer and symbolic details. Count everyone in a group in both originals.
- Keep a cross symmetrical, with a single intersection and equal arms. Check hands, faces and small symbols. Preserve logos exactly when permission to include them is clear. Only contribute art and source files you have rights to share.

## Compose for the device

The clock, title and two moving text lines cover the upper half. The central cross and beads run down the middle. Place a principal face near 70% across and 60% down as a starting point. For groups, keep faces on both sides of the central gap. Leave quiet space near the edge for the outer beads. Check these positions against the actual interface before accepting a crop.

For example, attach the [painted](img-466-png/libya01.png) and [graphic](img-466-png/graphic/libya01.png) references to a model and adapt this brief.

> Create a square devotional painting of [subject] in [setting]. Preserve [verified attributes]. Match the reference palette and light. Keep [faces] clear of the center line and outer ring. Place [landmark] in the distance. Use a simple foreground and leave the top calm enough for white lettering. No printed text or device graphics.

Then give the accepted painting and graphic reference to the model.

> Redraw the accepted composition as a clean graphic illustration. Preserve the number of people, expressions, positions, proportions, horizon and symbols. Use the second reference for color planes and line work. Keep the two styles aligned.

## Export and review a pull request

1. Save full-resolution masters in the appropriate folder under `Originals/`. Preserve older masters. Add both source paths to the base ID in `Originals/index.json` and record their SHA-256 digests in `Originals/SHA256SUMS`.
2. Export opaque RGB PNGs for `240`, `466`, `368x448` and `448x368`. Use proportional crops. Inspect round and rectangular previews at actual size, with the clock, two lines, cross and beads visible. Check both orientations, each style and both gallery themes. Recompose if a face is covered.
3. Use a short unique lowercase ID, for example `libya01`. In each size folder, put the painting at `libya01.png` and the graphic at `graphic/libya01.png`. Register both in each manifest array with IDs `libya01` and `libya01-graphic`. Append `?v=` and the first ten hexadecimal digits of the exported file’s SHA-256 digest to each URL.
4. Use the matching category ID, an English name, localized names in German, Polish, French, Italian, Spanish and Portuguese, and the Polish label with the graphic suffix where appropriate. Verify any biographical links. Keep optional motifs out of factory packages.
5. For a slideshow entry, follow the painted 466 record and its six translations. Verify the separate high-resolution hero crop in the intended mask. See [catalog usage](README.md) for mysteries and the originals guide for Marian and Jesus artwork.
6. Run `python3 Originals/check.py` and `git diff --check` from the repository root. Inspect the new URLs, hashes and pixel sizes. Include previews and reference links in the pull request. State which elements are symbolic.
