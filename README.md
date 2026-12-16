# SmartRosary Wallpaper

Wallpaper image source repository for SmartRosary device and app surfaces. It stores preset PNG files and manifests for 240 px, 466 px, 368 x 448 px, and 448 x 368 px device display variants.

<a href="https://buymeacoffee.com/drlechk"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy me a coffee" width="180"></a>

## What is in this repository

- `manifest.json` - top-level preset manifest grouped by display size.
- `img-240-png/` - 240 px wallpaper PNGs and `factory.json`.
- `img-466-png/` - 466 px wallpaper PNGs and `factory.json`.
- `img-368x448-png/` - 368 x 448 px wallpaper PNGs and `factory.json`.
- `img-448x368-png/` - 448 x 368 px wallpaper PNGs and `factory.json`.

## Usage

The firmware, dashboard, app, and installer workflows can use this repository as the source for available wallpaper presets. Keep `manifest.json` aligned with the PNG files that should be exposed to users.

The current manifest groups presets by display size:

- `240` for the smaller display target.
- `466` for the ESP32-S3 AMOLED display target.
- `368x448` for the ESP32-S3 Touch AMOLED 1.8 portrait target.
- `448x368` for the ESP32-S3 Touch AMOLED 1.8 landscape target.

Each `factory.json` lists the painted USB defaults in `files` and the matching illustrations in `graphic`. Every size starts with Fátima, Divine Mercy, Guadalupe, Częstochowa and Medjugorje. The 240 px set ends there. The three AMOLED sets add Joyful, Luminous, Sorrowful and Glorious, in that order. This leaves one of ten slots free. The catalog pairs each painted ID with its `-graphic` variant. PMK Düsseldorf is a separate preset showing the complete Madonna and Child banner with the white eagle and flags. The circular backing and church outline are omitted.

For updated artwork, use the first ten hexadecimal digits of the PNG SHA-256 digest as the v query parameter in the catalog URL. This refreshes previously cached presets in the companion app. Strip the query when checking local file paths. Keep plain filenames in factory.json.

## Validation

There is no build or test command documented for this repository. After changing presets:

```sh
python3 -m json.tool manifest.json
python3 -m json.tool img-240-png/factory.json
python3 -m json.tool img-466-png/factory.json
python3 -m json.tool img-368x448-png/factory.json
python3 -m json.tool img-448x368-png/factory.json
```

Also verify that each manifest URL points to a committed PNG file.

## License and credits

Credit **SmartRosary and its contributors**. Noncommercial forks and changes are permitted with attribution. See [LICENSE](LICENSE) and [third-party credits and dependencies](README-LICENSES.md).

## Gallery

Each display catalog includes painted and graphic versions of nine pilgrimage and devotional images, four mystery groups and 24 saints. The group IDs are `joyful`, `luminous`, `sorrowful` and `glorious`. The modern portraits include Carlo Acutis, John Paul II, Faustina Kowalska, Bernadette Soubirous, Thérèse of Lisieux, John Bosco, Padre Pio, Teresa of Calcutta and Maximilian Kolbe. Both Kolbe portraits are available. The ID `kolbe` keeps the original friar portrait. The additional `kolbe41` image shows him in prisoner clothing at Auschwitz I. The [Auschwitz-Birkenau State Museum](https://www.auschwitz.org/en/museum/news/64th-anniversary-of-the-death-of-st-maksymilian-kolbe-in-auschwitz%2C425.html) records his prisoner number as 16670. The suffix `-graphic` identifies the graphic variant. The additional shrines are Neviges, Gietrzwałd, La Salette and Lourdes. These optional shrines and saints do not change the model-specific Quick Start sets. The 466-pixel directory retains the two historic filename aliases for older clients.


### Earlier saints

The gallery also includes 15 earlier saints. Each has a painted and a graphic version for each of the four displays. These optional portraits are available through the gallery. Quick Start keeps the same images.

| ID | Saint | Polish name |
| --- | --- | --- |
| `joseph` | Joseph of Nazareth | Józef z Nazaretu |
| `peter` | Peter the Apostle | Piotr Apostoł |
| `paul` | Paul the Apostle | Paweł Apostoł |
| `magdalene` | Mary Magdalene | Maria Magdalena |
| `augustine` | Augustine of Hippo | Augustyn z Hippony |
| `nicholas` | Nicholas of Myra | Mikołaj z Miry |
| `benedict` | Benedict of Nursia | Benedykt z Nursji |
| `francis` | Francis of Assisi | Franciszek z Asyżu |
| `anthony` | Anthony of Padua | Antoni z Padwy |
| `clare` | Clare of Assisi | Klara z Asyżu |
| `catherine` | Catherine of Siena | Katarzyna ze Sieny |
| `avila` | Teresa of Ávila | Teresa z Ávili |
| `adalbert` | Adalbert of Prague | Wojciech |
| `jadwiga` | Jadwiga of Poland | Jadwiga Królowa |
| `stanislaus` | Stanislaus of Kraków | Stanisław ze Szczepanowa |
