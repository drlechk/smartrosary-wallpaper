# Smart Rosary wallpaper originals

Use the [source index](index.json) to find a wallpaper by its catalog ID. Remove the optional `-graphic` suffix before searching. An entry can point to several sheets for different formats or to both layers of the Düsseldorf artwork.

When adding a motif, save the original artwork here at its original resolution before generating display crops. Keep the existing sources, add the paths to the index and record the SHA-256 digest of each new file in [SHA256SUMS](SHA256SUMS). Run `python3 Originals/check.py` from the repository root before publishing. The check compares all display catalogs with the index and verifies every source file against its checksum.

For Fátima, Guadalupe, Częstochowa, Međugorje, Neviges, Gietrzwałd, La Salette, Lourdes and Divine Mercy, use the new paired masters listed first in the index. The left square is painted and the right square is graphic. The original, uncropped square is also suitable for the circular Marian pictures on the landing page. Earlier sources remain archived below.

For each arched Jesus slide, use the separate 4:3 painting in [Jesus](Jesus/) named `<id>-hero.png`, for example [Divine Mercy](Jesus/jezus-hero.png). These high-resolution adaptations follow the painted device motifs. Export the entire painting at 1080 × 810 with `cwebp -q 90 -m 5 -resize 1080 0` and update the first ten SHA-256 digits in the painted 466 entry's `hero.image` URL. Check the halo, hands and symbols inside the arch on phone and desktop. Keep the paired originals and device exports independent.

The [round Marian paintings](Mary/Round/) supply the landing page header independently of the device exports. Use the first matching round original in the index. Keep earlier versions for reference. The latest four mystery pairs use the same painted-left layout. Each new apostle sheet has three painted portraits above the corresponding graphic portraits.

These are the available source sheets at their generated resolution before cropping for the displays. On two-row sheets the painted illustrations are on top, the graphic illustrations below. The file names give the motif IDs from left to right. A wide sheet is an alternative landscape source. In the mixed Frassati sheet, use the separate Sheshan pair for the final wallpaper, painted on the left and graphic on the right.

The PMK folder contains the illustrated church background and the clipped parish banner. Keep the emblem's original proportions when placing it on the right. The SVG embeds the historical raster emblem. Only the banner is visible.

The [device catalog](../manifest.json) points only to device-size assets. Source sheets are excluded from app and installer downloads. See the [credits](../README-LICENSES.md).

- [aparecida-lujan-elcobre](Mary/aparecida-lujan-elcobre.png)
- [banneux-beauraing-pontmain](Mary/banneux-beauraing-pontmain.png)
- [cartago-quebec-champion](Mary/cartago-quebec-champion.png)
- [chiquin-lajas-copacabana](Mary/chiquin-lajas-copacabana.png)
- [guadalupe-czestochowa-wide](Mary/guadalupe-czestochowa-wide.png)
- [guadalupe-czestochowa](Mary/guadalupe-czestochowa.png)
- [kibeho-algiers-harissa](Mary/kibeho-algiers-harissa.png)
- [knock-montserrat-lichen](Mary/knock-montserrat-lichen.png)
- [loreto-pompeii-syracuse](Mary/loreto-pompeii-syracuse.png)
- [mariazell-einsiedeln-altoet](Mary/mariazell-einsiedeln-altoet.png)
- [nazareth-carmel-zeitoun](Mary/nazareth-carmel-zeitoun.png)
- [neviges-gietrzwald-lasalette-lourdes-wide](Mary/neviges-gietrzwald-lasalette-lourdes-wide.png)
- [neviges-gietrzwald-lasalette-lourdes](Mary/neviges-gietrzwald-lasalette-lourdes.png)
- [paris-lepuy-rocamadour](Mary/paris-lepuy-rocamadour.png)
- [sheshan](Mary/sheshan.png)
- [velankanni-lavang-manaoag](Mary/velankanni-lavang-manaoag.png)
- [vilnius-siluva-mariabist](Mary/vilnius-siluva-mariabist.png)
- [walsingham-sydney-zaragoza](Mary/walsingham-sydney-zaragoza.png)
- [yama-kiwamir-meryemana](Mary/yama-kiwamir-meryemana.png)
- [zarvany-levoca-kalwaria](Mary/zarvany-levoca-kalwaria.png)
- [frassati-akita-sheshan](Mixed/frassati-akita-sheshan.png)
- [jezus-fatima-medjugorje-wide](Mixed/jezus-fatima-medjugorje-wide.png)
- [jezus-fatima-medjugorje](Mixed/jezus-fatima-medjugorje.png)
- [joyful-luminous-sorrowful-glorious-wide](Mysteries/joyful-luminous-sorrowful-glorious-wide.png)
- [joyful-luminous-sorrowful-glorious](Mysteries/joyful-luminous-sorrowful-glorious.png)
- [banner](PMK/banner.svg)
- [st-maria-in-den-benden](PMK/st-maria-in-den-benden.png)
- [acutis-jp2-faustina](Saints/acutis-jp2-faustina.png)
- [adalbert-jadwiga-stanislaus](Saints/adalbert-jadwiga-stanislaus.png)
- [aquinas-dominic-albertus](Saints/aquinas-dominic-albertus.png)
- [bakhita-lwanga-porres](Saints/bakhita-lwanga-porres.png)
- [benedict-francis-anthony](Saints/benedict-francis-anthony.png)
- [bernadette-therese-bosco](Saints/bernadette-therese-bosco.png)
- [charbel-couderc-eymard](Saints/charbel-couderc-eymard.png)
- [clare-catherine-avila](Saints/clare-catherine-avila.png)
- [goretti-mazzarello-savio](Saints/goretti-mazzarello-savio.png)
- [hildegard-joan-ignatius](Saints/hildegard-joan-ignatius.png)
- [joseph-peter-paul](Saints/joseph-peter-paul.png)
- [kolbe41-original-graphic](Saints/kolbe41-original-graphic.png)
- [kolbe41-original-painted](Saints/kolbe41-original-painted.png)
- [kolbe41-round-graphic](Saints/kolbe41-round-graphic.png)
- [kolbe41-round-painted](Saints/kolbe41-round-painted.png)
- [magdalene-augustine-nicholas](Saints/magdalene-augustine-nicholas.png)
- [neumann-cabrini-seton](Saints/neumann-cabrini-seton.png)
- [pio-teresa-kolbe](Saints/pio-teresa-kolbe.png)
- [piusx-claret-pallotti](Saints/piusx-claret-pallotti.png)
- [rita-bobola-kinga](Saints/rita-bobola-kinga.png)
- [stein-chmiel-raphael](Saints/stein-chmiel-raphael.png)
- [vianney-gemma-gabriel](Saints/vianney-gemma-gabriel.png)
- [sacred-blood-holyname](Jesus/sacred-blood-holyname.png)
- [king-peace-shepherd](Jesus/king-peace-shepherd.png)
- [gethsemane-eccehomo-cross](Jesus/gethsemane-eccehomo-cross.png)
- [risen-ascension-bread](Jesus/risen-ascension-bread.png)
- [light-teacher-healer](Jesus/light-teacher-healer.png)
- [nativity-carpenter-baptism](Jesus/nativity-carpenter-baptism.png)
- [priest-eucharist-vine](Jesus/priest-eucharist-vine.png)
- [comfort-well-pantocrat](Jesus/comfort-well-pantocrat.png)
- [chiara-gianna-joselito](Saints/chiara-gianna-joselito.png)
- [john23-paul6-romero](Saints/john23-paul6-romero.png)
- [jacinta-francisco-escriva](Saints/jacinta-francisco-escriva.png)
- [foucauld-brandsma-mandic](Saints/foucauld-brandsma-mandic.png)
- [bessette-drexel-cope](Saints/bessette-drexel-cope.png)
- [urszula-pelczar-gorazd](Saints/urszula-pelczar-gorazd.png)
- [hurtado-andes-dulce](Saints/hurtado-andes-dulce.png)
- [alphonsa-thresia-euphrasia](Saints/alphonsa-thresia-euphrasia.png)
- [toribio-magallanes-hernandez](Saints/toribio-magallanes-hernandez.png)
- [peterrot-longo-maloyan](Saints/peterrot-longo-maloyan.png)
- [elisabeth-mackillop-troncatti](Saints/elisabeth-mackillop-troncatti.png)
- [orione-guanella-moscati](Saints/orione-guanella-moscati.png)

The following pairs replace the older depictions of Jesus carrying the cross. Each original shows the painted version on the left and the graphic version on the right. Earlier source sheets are retained for reference.

- [cross-pair](Jesus/cross-pair.png)
- [sorrowful-pair](Mysteries/sorrowful-pair.png)

Both Polish priests have their own source pair, painted on the left and graphic on the right.

- [Jerzy Popiełuszko](Saints/popiel-pair.png)
- [Michał Sopoćko](Saints/sopocko-pair.png)

### Blessed figures

Use the following pairs without halos for all four displays. The painted portrait is on the left and the graphic portrait on the right. Previous artwork stays in the archive for reference.

- [Chiara Luce Badano](Saints/chiara-without-halo.png)
- [Jerzy Popiełuszko](Saints/popiel-without-halo.png)
- [Michał Sopoćko](Saints/sopocko-without-halo.png)

The ten [martyr sheets](Martyrs/) each have three painted images above three graphic images. Read the IDs in each file name from left to right. The seven Libya sheets cover libya01 through libya21. These are artistic commemorations. See [credits and sources](../README-LICENSES.md).

The [Patrons](Patrons/) and [Angels](Angels/) masters each contain three painted squares on top and the matching graphic versions below. The file names list the IDs from left to right. The national flag and local setting distinguish a patronage scene from a general portrait.
- [sorrowful-v3-pair](Mysteries/sorrowful-v3-pair.png)
- [joy1-pair](Mysteries/joy1-pair.png)
- [joy2-pair](Mysteries/joy2-pair.png)
- [joy3-pair](Mysteries/joy3-pair.png)
- [joy4-pair](Mysteries/joy4-pair.png)
- [joy5-pair](Mysteries/joy5-pair.png)
- [lum1-pair](Mysteries/lum1-pair.png)
- [lum2-pair](Mysteries/lum2-pair.png)
- [lum3-pair](Mysteries/lum3-pair.png)
- [lum4-pair](Mysteries/lum4-pair.png)
- [lum5-pair](Mysteries/lum5-pair.png)
- [sor1-pair](Mysteries/sor1-pair.png)
- [sor2-v2-pair](Mysteries/sor2-v2-pair.png)
- [sor2-pair](Mysteries/sor2-pair.png)
- [sor3-pair](Mysteries/sor3-pair.png)
- [sor4-pair](Mysteries/sor4-pair.png)
- [sor5-pair](Mysteries/sor5-pair.png)
- [glo1-pair](Mysteries/glo1-pair.png)
- [glo2-pair](Mysteries/glo2-pair.png)
- [glo3-pair](Mysteries/glo3-pair.png)
- [glo4-pair](Mysteries/glo4-pair.png)
- [glo5-pair](Mysteries/glo5-pair.png)

### Round mystery artwork

These paired originals extend the foreground for the landing page. The filename gives the left and right IDs. Only the listed panels are used. Device exports still use the original painted and graphic masters.

- [sor1 (right)](Mysteries/Round/lum4-sor1.png)
- [glo1 (right)](Mysteries/Round/sor5-glo1.png)
- [glo2 (left), glo4 (right)](Mysteries/Round/glo2-glo4.png)
- [glo5 (left), lum5 (right)](Mysteries/Round/glo5-lum5.png)
- [lum4 (left), joy5 (right)](Mysteries/Round/lum4-joy5.png)
- [sor5 (left), lum1 (right)](Mysteries/Round/sor5-lum1.png)

[Other](Other/) contains six full-resolution originals. Each painted image has a corresponding source ending in `-graphic.png`.
