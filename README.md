# Web 1. GEO (geodeziemorava.cz)

Statický web geodetické společnosti 1. Geo, spol. s r.o. Je postavený v Hugu, bez cizí šablony a bez frameworku. Na server jde jen hotové HTML, CSS a SVG.

## Spuštění

```sh
brew install hugo                       # jednorázově
hugo server --environment demo          # náhled s lištou „ukázka“ na http://localhost:1313/
hugo --gc --minify                      # ostrý build do public/ pro hosting
```

## Kde co je

| Co | Kde |
|---|---|
| Texty stránek | `content/` (Markdown). Úvodní stránka je `content/_index.md`, v úvodní hlavičce souboru. |
| Menu, údaje o firmě, kontakty | `config/_default/hugo.toml` |
| Šablony | `layouts/` (`home.html`, `page.html`, `contact.html`, `_partials/`) |
| Styl | `assets/css/main.css` |
| Pozadí s vrstevnicemi | `static/img/contours.svg` (vygeneruje ho `python3 scripts/contours.py`) |
| Úvodní obrázek | `assets/img/hero-total-station.jpg`, cesta v `params.heroImage` v `hugo.toml`. Hugo z něj dělá WebP v několika šířkách. Prázdná cesta znamená zástupnou kresbu. |
| Logo a favicon | `assets/img/logo.png` (světlé pozadí), `logo-light.png` (patička), `static/img/favicon-32.png` a `apple-touch-icon.png`. Vyrábí je `scripts/logo_assets.py` v projektu migrace z originálu loga. |
| Novinky | `content/aktuality/`, zatím vypnuté (`draft: true`). Postup zapnutí je v tom souboru. |

## Prostředí

- **demo** (`config/demo/`): `noindex`, `robots.txt` všechno zakazuje, lišta „ukázka“ a formulář jen předvede odeslání. Používá se pro GitHub Pages.
- **production** (výchozí pro `hugo`): `canonical`, sitemap, formulář odesílá na `poptavka.php`.

## Demo na GitHub Pages

Workflow `.github/workflows/demo-pages.yml` sestaví a nasadí demo při každém pushi do `master`.

Jednorázově v repu nastav **Settings → Pages → Source: GitHub Actions**.

- Na bezplatném účtu fungují Pages jen u veřejného repa.
- Adresa dema je `https://<účet>.github.io/<repo>/`. Odkazy v šablonách proto vždy jdou přes `relURL` nebo `.RelPermalink`, nikdy natvrdo od `/`.

## Hotovo jindy

- `static/poptavka.php`: odeslání formuláře na hostingu. Ochrana proti spamu: pole `web` je past a `t` nese čas vykreslení.
- `.htaccess`: přesměrování starých adres (301) podle mapy v podkladech projektu.
- Fotky referencí, až dorazí.
