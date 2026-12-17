# SmartRosary Wallpaper

Wallpaper image source repository for SmartRosary device and app surfaces. It stores preset PNG files and manifests for 240 px, 466 px, 368 x 448 px, and 448 x 368 px device display variants.

<a href="https://buymeacoffee.com/drlechk"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy me a coffee" width="180"></a>

See the [artwork and prompting guide](STYLE_GUIDE.md) before contributing a wallpaper.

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

Each `factory.json` lists the painted USB defaults in `files` and the matching illustrations in `graphic`. Every size starts with Fátima, Divine Mercy, Guadalupe, Częstochowa and Medjugorje. The 240 px set ends there. The three AMOLED sets add Joyful, Luminous, Sorrowful and Glorious, in that order. This leaves one of ten slots free. The catalog pairs each painted ID with its `-graphic` variant. PMK Düsseldorf is a separate preset with the enlarged parish banner and an illustration of St. Maria in den Benden, Düsseldorf.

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

See [Originals](Originals/README.md) for the full-resolution sheets and checksums. The catalog includes an explicit `category` for every wallpaper from [categories.json](categories.json). Optional fields include a short `name` and language-specific `names` fields. Saint names include the localized title. The original `label` remains available to older clients.

Each display catalog includes painted and graphic versions of 55 Marian sites, 25 images of Jesus including Divine Mercy, four mystery groups, 103 saints and three beatified people. The group IDs are `joyful`, `luminous`, `sorrowful` and `glorious`. The modern portraits include St. Carlo Acutis, St. John Paul II, St. Faustina Kowalska, St. Bernadette Soubirous, St. Thérèse of Lisieux, St. John Bosco, St. Padre Pio, St. Teresa of Calcutta and St. Maximilian Kolbe. Both Kolbe portraits are available. The ID `kolbe` keeps the original friar portrait. The additional `kolbe41` image shows him in prisoner clothing at Auschwitz I. The [Auschwitz-Birkenau State Museum](https://www.auschwitz.org/en/museum/news/64th-anniversary-of-the-death-of-st-maksymilian-kolbe-in-auschwitz%2C425.html) records his prisoner number as 16670. The suffix `-graphic` identifies the graphic variant. The original Marian collection includes Fátima, Guadalupe, Częstochowa, Međugorje, Neviges, Gietrzwałd, La Salette and Lourdes. These optional shrines and saints do not change the model-specific Quick Start sets. The 466-pixel directory retains the two historic filename aliases for older clients.


### Marian sites around the world

The Mary filter includes these 15 additional destinations. Use the base ID for the painted illustration or append `-graphic` for the graphic style. For new Marian sites, include `"category": "mary"` and the same short place `name` in both styles and all sizes. Keep `label` for older clients.

| ID | Place | Country | Polish label |
| --- | --- | --- | --- |
| `aparecida` | Aparecida | Brazil | Matka Boża z Aparecidy |
| `lujan` | Luján | Argentina | Matka Boża z Luján |
| `elcobre` | El Cobre | Cuba | Matka Boża Miłosierdzia z El Cobre |
| `velankanni` | Velankanni | India | Matka Boża Dobrego Zdrowia z Velankanni |
| `lavang` | La Vang | Vietnam | Matka Boża z La Vang |
| `manaoag` | Manaoag | Philippines | Matka Boża z Manaoag |
| `kibeho` | Kibeho | Rwanda | Matka Boża z Kibeho |
| `algiers` | Notre-Dame d’Afrique | Algeria | Matka Boża Afrykańska z Algieru |
| `harissa` | Harissa | Lebanon | Matka Boża Libańska z Harissy |
| `knock` | Knock | Ireland | Matka Boża z Knock |
| `montserrat` | Montserrat | Spain | Matka Boża z Montserrat |
| `lichen` | Licheń | Poland | Matka Boża Licheńska |
| `walsingham` | Walsingham | England | Matka Boża z Walsingham |
| `sydney` | Sydney | Australia | Maryja Wspomożycielka Wiernych z Sydney |
| `zaragoza` | Zaragoza | Spain | Matka Boża z Pilar w Saragossie |

### Further pilgrimage destinations

| ID | Place | Country |
| --- | --- | --- |
| `akita` | Akita | Japan |
| `sheshan` | Sheshan | China |
| `loreto` | Loreto | Italy |
| `pompeii` | Pompei | Italy |
| `syracuse` | Siracusa | Italy |
| `mariazell` | Mariazell | Austria |
| `einsiedeln` | Einsiedeln | Switzerland |
| `altoet` | Altötting | Germany |
| `banneux` | Banneux | Belgium |
| `beauraing` | Beauraing | Belgium |
| `pontmain` | Pontmain | France |
| `paris` | Rue du Bac · Paris | France |
| `lepuy` | Le Puy-en-Velay | France |
| `rocamadour` | Rocamadour | France |
| `vilnius` | Vilnius · Aušros Vartai | Lithuania |
| `siluva` | Šiluva | Lithuania |
| `mariabist` | Marija Bistrica | Croatia |
| `zarvany` | Zarvanytsia | Ukraine |
| `levoca` | Levoča | Slovakia |
| `kalwaria` | Kalwaria Zebrzydowska | Poland |
| `nazareth` | Nazareth | Israel |
| `carmel` | Mount Carmel · Haifa | Israel |
| `zeitoun` | Zeitoun | Egypt |
| `yama` | Yamoussoukro | Côte d’Ivoire |
| `kiwamir` | Kiwamirembe | Uganda |
| `meryemana` | Meryem Ana Evi | Türkiye |
| `chiquin` | Chiquinquirá | Colombia |
| `lajas` | Las Lajas | Colombia |
| `copacabana` | Copacabana | Bolivia |
| `cartago` | Cartago | Costa Rica |
| `quebec` | Cap-de-la-Madeleine | Canada |
| `champion` | Champion · Wisconsin | United States |

### Apostles

The Apostles filter also shows these saints under Saints. Peter and Paul retain their existing IDs. Matthias is included in the Twelve, and Paul and Barnabas are also represented. Each person has both styles.

| ID | English | Polish |
| --- | --- | --- |
| `andrew` | St. Andrew | św. Andrzej |
| `james` | St. James the Greater | św. Jakub Starszy |
| `john` | St. John the Apostle | św. Jan Apostoł |
| `philip` | St. Philip | św. Filip |
| `barthol` | St. Bartholomew | św. Bartłomiej |
| `thomas` | St. Thomas the Apostle | św. Tomasz Apostoł |
| `matthew` | St. Matthew | św. Mateusz |
| `jamesless` | St. James the Less | św. Jakub Młodszy |
| `jude` | St. Jude Thaddeus | św. Juda Tadeusz |
| `simon` | St. Simon the Zealot | św. Szymon Gorliwy |
| `matthias` | St. Matthias | św. Maciej |
| `barnabas` | St. Barnabas | św. Barnaba |

### Additional saints

| ID | English | Polish |
| --- | --- | --- |
| `aquinas` | St. Thomas Aquinas | św. Tomasz z Akwinu |
| `dominic` | St. Dominic | św. Dominik Guzmán |
| `albertus` | St. Albert the Great | św. Albert Wielki |
| `hildegard` | St. Hildegard of Bingen | św. Hildegarda z Bingen |
| `joan` | St. Joan of Arc | św. Joanna d’Arc |
| `ignatius` | St. Ignatius of Loyola | św. Ignacy Loyola |
| `vianney` | St. John Vianney | św. Jan Maria Vianney |
| `gemma` | St. Gemma Galgani | św. Gemma Galgani |
| `gabriel` | St. Gabriel of Our Lady of Sorrows | św. Gabriel od Matki Bożej Bolesnej |
| `neumann` | St. John Neumann | św. Jan Nepomucen Neumann |
| `cabrini` | St. Frances Xavier Cabrini | św. Franciszka Ksawera Cabrini |
| `seton` | St. Elizabeth Ann Seton | św. Elżbieta Anna Seton |
| `stein` | St. Edith Stein | św. Edyta Stein |
| `chmiel` | St. Brother Albert Chmielowski | św. Brat Albert Chmielowski |
| `raphael` | St. Raphael Kalinowski | św. Rafał Kalinowski |
| `bakhita` | St. Josephine Bakhita | św. Józefina Bakhita |
| `lwanga` | St. Charles Lwanga | św. Karol Lwanga |
| `porres` | St. Martin de Porres | św. Marcin de Porres |
| `charbel` | St. Charbel Makhlouf | św. Charbel Makhlouf |
| `couderc` | St. Thérèse Couderc | św. Teresa Couderc |
| `eymard` | St. Peter Julian Eymard | św. Piotr Julian Eymard |
| `goretti` | St. Maria Goretti | św. Maria Goretti |
| `mazzarello` | St. Maria Domenica Mazzarello | św. Maria Dominika Mazzarello |
| `savio` | St. Dominic Savio | św. Dominik Savio |
| `piusx` | St. Pius X | św. Pius X |
| `claret` | St. Anthony Mary Claret | św. Antoni Maria Claret |
| `pallotti` | St. Vincent Pallotti | św. Wincenty Pallotti |
| `rita` | St. Rita of Cascia | św. Rita z Cascii |
| `bobola` | St. Andrew Bobola | św. Andrzej Bobola |
| `kinga` | St. Kinga of Poland | św. Kinga |
| `frassati` | St. Pier Giorgio Frassati | św. Piotr Jerzy Frassati |

### Earlier saints

The gallery also includes 16 earlier saints. Each has a painted and a graphic version for each of the four displays. These optional portraits are available through the gallery. Quick Start keeps the same images.

| ID | Saint | Polish name |
| --- | --- | --- |
| `dismas` | [St. Dismas, the Good Thief](https://www.vaticannews.va/it/santo-del-giorno/03/25.html) | św. Dyzma, Dobry Łotr |
| `joseph` | St. Joseph of Nazareth | św. Józef z Nazaretu |
| `peter` | St. Peter the Apostle | św. Piotr Apostoł |
| `paul` | St. Paul the Apostle | św. Paweł Apostoł |
| `magdalene` | St. Mary Magdalene | św. Maria Magdalena |
| `augustine` | St. Augustine of Hippo | św. Augustyn z Hippony |
| `nicholas` | St. Nicholas of Myra | św. Mikołaj z Miry |
| `benedict` | St. Benedict of Nursia | św. Benedykt z Nursji |
| `francis` | St. Francis of Assisi | św. Franciszek z Asyżu |
| `anthony` | St. Anthony of Padua | św. Antoni z Padwy |
| `clare` | St. Clare of Assisi | św. Klara z Asyżu |
| `catherine` | St. Catherine of Siena | św. Katarzyna ze Sieny |
| `avila` | St. Teresa of Ávila | św. Teresa z Ávili |
| `adalbert` | St. Adalbert of Prague | św. Wojciech |
| `jadwiga` | St. Jadwiga of Poland | św. Jadwiga Królowa |
| `stanislaus` | St. Stanislaus of Kraków | św. Stanisław ze Szczepanowa |

### Jesus

The existing Divine Mercy image keeps its ID `jezus`. These 24 additional images take inspiration from the [Sacred Heart](https://www.usccb.org/prayers/litany-sacred-heart-jesus), [Precious Blood](https://www.usccb.org/prayers/litany-most-precious-blood) and [Holy Name](https://www.usccb.org/prayers/litany-holy-name-jesus) litanies. Related invocations share a scene. Each image has painted and graphic versions.

| ID | English | Polish |
| --- | --- | --- |
| `sacred` | Sacred Heart of Jesus | Najświętsze Serce Jezusa |
| `blood` | Precious Blood of Jesus | Najdroższa Krew Jezusa |
| `holyname` | Holy Name of Jesus | Najświętsze Imię Jezus |
| `king` | Christ the King | Chrystus Król |
| `peace` | Prince of Peace | Książę Pokoju |
| `shepherd` | Good Shepherd | Dobry Pasterz |
| `gethsemane` | Jesus in Gethsemane | Jezus w Ogrójcu |
| `eccehomo` | Ecce Homo | Ecce Homo |
| `cross` | Jesus carries the cross | Jezus niesie krzyż |
| `risen` | The risen Christ | Zmartwychwstały |
| `ascension` | Ascension | Wniebowstąpienie Pańskie |
| `bread` | Bread of Life | Chleb życia |
| `light` | Light of the World | Światłość świata |
| `teacher` | Jesus the Teacher | Jezus Nauczyciel |
| `healer` | Jesus the Healer | Jezus Uzdrowiciel |
| `nativity` | Nativity | Narodzenie Jezusa |
| `carpenter` | Jesus in Nazareth | Jezus w Nazarecie |
| `baptism` | Baptism of Jesus | Chrzest Jezusa |
| `priest` | Christ the eternal High Priest | Chrystus, Wieczny Kapłan |
| `eucharist` | Jesus in the Eucharist | Jezus w Eucharystii |
| `vine` | The true vine | Prawdziwy krzew winny |
| `comfort` | Comfort of the afflicted | Pociecha strapionych |
| `well` | Fountain of Life | Źródło życia |
| `pantocrat` | Christ Pantocrator | Chrystus Pantokrator |

### Modern portraits

Each person has a separate painted and graphic wallpaper in all four display sizes. The Saints gallery also includes [Blessed Chiara Luce Badano](https://www.causesanti.va/it/santi-e-beati/chiara-badano.html). Her title reflects her beatification in 2010. The Polish priests [Blessed Jerzy Popiełuszko](https://www.causesanti.va/it/santi-e-beati/jerzy-popieluszko.html) and [Blessed Michał Sopoćko](https://www.causesanti.va/it/santi-e-beati/michal-sopocko.html) have separate entries in both styles. The collection includes five of the people [canonized on 19 October 2025](https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2025/10/19/251019a.html).

| ID | English | Polish |
| --- | --- | --- |
| `chiara` | Bl. Chiara Luce Badano | bł. Chiara Luce Badano |
| `gianna` | St. Gianna Beretta Molla | św. Joanna Beretta Molla |
| `joselito` | St. José Sánchez del Río | św. José Sánchez del Río |
| `john23` | St. John XXIII | św. Jan XXIII |
| `paul6` | St. Paul VI | św. Paweł VI |
| `romero` | St. Óscar Romero | św. Óscar Romero |
| `jacinta` | St. Jacinta Marto | św. Hiacynta Marto |
| `francisco` | St. Francisco Marto | św. Franciszek Marto |
| `escriva` | St. Josemaría Escrivá | św. Josemaría Escrivá |
| `foucauld` | St. Charles de Foucauld | św. Karol de Foucauld |
| `brandsma` | St. Titus Brandsma | św. Tytus Brandsma |
| `mandic` | St. Leopold Mandić | św. Leopold Mandić |
| `bessette` | St. André Bessette | św. Andrzej Bessette |
| `drexel` | St. Katharine Drexel | św. Katarzyna Drexel |
| `cope` | St. Marianne Cope | św. Marianna Cope |
| `urszula` | St. Urszula Ledóchowska | św. Urszula Ledóchowska |
| `pelczar` | St. Józef Sebastian Pelczar | św. Józef Sebastian Pelczar |
| `gorazd` | St. Zygmunt Gorazdowski | św. Zygmunt Gorazdowski |
| `hurtado` | St. Alberto Hurtado | św. Albert Hurtado |
| `andes` | St. Teresa of the Andes | św. Teresa z Andów |
| `dulce` | St. Dulce of the Poor | św. Dulce od Ubogich |
| `alphonsa` | St. Alphonsa of India | św. Alfonsa z Indii |
| `thresia` | St. Mariam Thresia | św. Mariam Thresia |
| `euphrasia` | St. Euphrasia Eluvathingal | św. Euphrasia Eluvathingal |
| `toribio` | St. Toribio Romo | św. Toribio Romo |
| `magallanes` | St. Cristóbal Magallanes | św. Cristóbal Magallanes |
| `hernandez` | St. José Gregorio Hernández | św. José Gregorio Hernández |
| `peterrot` | St. Peter To Rot | św. Piotr To Rot |
| `longo` | St. Bartolo Longo | św. Bartolo Longo |
| `maloyan` | St. Ignatius Maloyan | św. Ignacy Maloyan |
| `elisabeth` | St. Elizabeth of the Trinity | św. Elżbieta od Trójcy Przenajświętszej |
| `mackillop` | St. Mary MacKillop | św. Maria MacKillop |
| `troncatti` | St. Maria Troncatti | św. Maria Troncatti |
| `orione` | St. Luigi Orione | św. Alojzy Orione |
| `guanella` | St. Luigi Guanella | św. Alojzy Guanella |
| `moscati` | St. Giuseppe Moscati | św. Józef Moscati |
| `popiel` | Bl. Jerzy Popiełuszko | bł. ks. Jerzy Popiełuszko |
| `sopocko` | Bl. Michał Sopoćko | bł. ks. Michał Sopoćko |

## Gallery categories

[Category manifest](categories.json) version 1 supplies the filter order, stable IDs and localized names. The clients add “All” themselves. Entries in the [image catalog](manifest.json) belong to their primary category and to any additional groups that name their base ID in `include`. Both styles share memberships. For example, Peter belongs to Saints and Apostles and counts once per style in All. The Parish filter keeps the original `community` ID. Provide English as the fallback language.

The USB gallery loads both manifests and the selected device images directly from this repository. Only the two fixed Quick Start styles and their previews ship with the installer. The files on a rosary are unaffected by category changes.

## Martyrs

The [Martyrs category](categories.json) includes earlier portraits through the shared category index. New pairs depict Stephen, Lawrence, Cecilia, Jacques Hamel, Akash Bashir, Shahbaz Bhatti, Leonella Sgorbati, Ragheed Ganni, Andrea Santoro and the [21 martyrs of Libya](https://press.vatican.va/content/francesco/en/speeches/2023/may/documents/20230511-patriarca-tawadrosii.html). Search by name or by 2015 to find the Libyan group. The category commemorates their witness and does not imply a particular stage of canonization.

Missing a saint? [Suggest a wallpaper in a public GitHub issue](https://github.com/drlechk/smartrosary-wallpaper/issues/new?title=Wallpaper%20request%3A%20). Please include the name and any identifying attributes, without personal prayer requests.

## Official profiles

The optional `infoUrl` in [manifest.json](manifest.json) links to a publicly available Vatican profile or article. Set `infoGroup` to true for a shared account of several people. Use the same values for both styles and all four sizes, and keep them in the online catalog. Verify the destination and identity before publication. Source languages vary. The gallery displays a language code, opens a new tab only on request, and never embeds third-party content.

The [Dicastery for the Causes of Saints](https://www.causesanti.va/it/search-saint.html), [Vatican News](https://www.vaticannews.va/en/saints.html) and the [Holy See](https://www.vatican.va/) are external sources. A reference does not indicate endorsement or establish canonical status.

## Landing page slideshow

The published gallery manifest also supplies the header. Add a normal wallpaper entry to reach the next page load after the GitHub cache refreshes. The landing page groups Jesus, Mary (including `pmkdus`) saints (including apostles and martyrs) and individual mysteries. Each Marian or mystery group shows three distinct subjects. Each Jesus group shows one. A subject uses the painted version when available, otherwise the graphic version. The four sets of mysteries and unrelated community logos stay in the gallery.

Put optional `hero` metadata on the painted **466** row only. The other sizes and firmware packages need no copies. Each `text` language has an array containing the emphasized heading and a short original prayer. An optional third value of `","` joins the heading to the opening. Use de, pl, en, fr, es and pt. Keep local grammatical forms, especially Polish. The site falls back to the localized catalog name and a category prayer for missing translations.

* Marian entries can include `place` and an ISO two-letter `country`. Keep dedicated circular crops in [hero](hero) and source art in [Originals](Originals). The optional `image` is a relative WebP URL with a content hash. The device PNG is the default.
* Use `gender` (m or f) with unprefixed saint names and `blessed` for beatified people. Use `memorial` for a remembrance without claiming a canonical title. Without an explicit status the site uses the catalog name as supplied.
* Set `hero` to false to opt an entry out. Validate with `python3 Originals/check.py`. The USB installer loads the gallery directly and keeps only Quick Start previews and packages locally.

## Patron saints and angels

The gallery contains 18 national patronage scenes. Each is a separate subject with a flag and a local landmark. Countries can have several patrons. The table gives one example per country and links to the source for that choice. Michael also has a separate archangel portrait. All entries come in painted and graphic styles.

| ID | Country and patron | Source |
|---|---|---|
| `patpl` | Poland · St. Stanislaus of Kraków | [Reference](https://www.vatican.va/archive/aas/documents/AAS-71-1979-ocr.pdf#page=710) |
| `patde` | Germany · St. Michael the Archangel | [Reference](https://www2.bistum-augsburg.de/heilige-des-tages/kalender/michael_id754355) |
| `patit` | Italy · St. Francis of Assisi | [Reference](https://www.chiesacattolica.it/wp-content/uploads/sites/31/2022/09/05/VersoAssisi_Sussidio.pdf#page=9) |
| `patfr` | France · St. Joan of Arc (secondary patron) | [Reference](https://eglise.catholique.fr/espace-presse/communiques-de-presse/369093-fete-de-lassomption/) |
| `pates` | Spain · St. James the Greater | [Reference](https://www.conferenciaepiscopal.es/wp-content/uploads/2025/12/WEB_CLP-2025-2026.pdf#page=253) |
| `patpt` | Portugal · Immaculate Conception | [Reference](https://www.patriarcado-lisboa.pt/site/index.php?id=13915) |
| `patie` | Ireland · St. Patrick | [Reference](https://www.catholicbishops.ie/2018/03/16/saint-patrick-patron-saint-of-ireland/) |
| `patat` | Austria · St. Leopold III | [Reference](https://www.erzdioezese-wien.at/pages/pfarren/9337/mitteilungenseelsorgeraum/heilige/hlleopold) |
| `pathu` | Hungary · St. Stephen of Hungary | [Reference](https://www.vatican.va/content/john-paul-ii/en/letters/1978/documents/hf_jp-ii_let_19781202_vescovi-ungheria.html) |
| `patmx` | Mexico · Our Lady of Guadalupe | [Reference](https://www.vatican.va/content/john-paul-ii/es/angelus/1992/documents/hf_jp-ii_ang_19920126.html) |
| `patbr` | Brazil · Our Lady of Aparecida | [Reference](https://www.cnbb.org.br/padroeira-do-brasil-2/) |
| `patar` | Argentina · Our Lady of Luján | [Reference](https://episcopado.org/assetsweb/cont/4666/entronizacion_del_mosaico_de_nuestra_senora_de_lujan_en_los_jardines_vaticanos._090925.pdf#page=1) |
| `patus` | United States · Immaculate Conception | [Reference](https://www.usccb.org/prayer-and-worship/liturgical-year-and-calendar/proper-calendar) |
| `patca` | Canada · St. Joseph | [Reference](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/march/documents/hf_jp-ii_spe_19940318_scuole-cattoliche-toronto.pdf#page=2) |
| `patco` | Colombia · Our Lady of Chiquinquirá | [Reference](https://www.cec.org.co/jurisdicciones/di%C3%B3cesis/di%C3%B3cesis-de-chiquinquir%C3%A1) |
| `patph` | Philippines · Immaculate Conception | [Reference](https://cbcpnews.net/cbcpnews/wp-content/uploads/2023/12/CBCP-Monitor-Vol-26-No-11-WEB.pdf#page=14) |
| `patin` | India · St. Francis Xavier | [Reference](https://www.archdioceseofhyderabad.org/downloads/ordo/Archdiocese-Hyderabad--ORDO-TCBC-2025-26.pdf#page=52) |
| `patng` | Nigeria · Our Lady Queen of Nigeria | [Reference](https://lagosarchdiocese.org/thursday-october-1-2026-our-lady-queen-patroness-of-nigeria-solemnity/) |

The [three archangels](https://www.vaticannews.va/en/saints/09/29.html) are Michael (`angelm`), Gabriel (`angelg`) and Raphael (`angelr`). The IDs `gabriel` and `raphael` remain reserved for the existing portraits of St. Gabriel of Our Lady of Sorrows and St. Raphael Kalinowski.

### Individual mysteries

All twenty decades are available in painted and graphic styles under Mysteries. The prefixes `joy`, `lum`, `sor` and `glo` identify the four sets. Numbers 1–5 follow the prayer order. These optional images are excluded from both factory packages. The four original group images remain available.

The landing page selects three individual mysteries each time this group appears from painted 466 entries with a `hero` object. Each provides a full-resolution square WebP for the circular frame. Set `hero.mysterySet` to `joyful`, `luminous`, `sorrowful` or `glorious` for the star, chalice, cross or crown. Each language in `hero.reflections` has three strings for the opening, italic emphasis and short meditation. Keep `hero.text` as a fallback for older clients. Gallery titles stay in `names`. The device crops leave room for the prayer text and the central cross.

The Other category offers Spiritual Adoption, Prayer for an Unborn Child and the Living Rosary in painted and graphic styles. They are optional gallery images.

### The 21 martyrs of Libya

The optional group image `libya` and its graphic companion depict [the 21 martyrs](https://www.vaticannews.va/en/vatican-city/news/2024-02/vatican-coptic-martyrs-feast-first-ecumenical-prayer.html) in prayer. The clouds hold a symbolic view of their [memorial church in al-Our, Egypt](https://en.wataninet.com/coptic-affairs-coptic-affairs/coptic-affairs/inside-and-outside-egypt-commemorating-the-21/48180/). The 21 individual portraits remain available.
