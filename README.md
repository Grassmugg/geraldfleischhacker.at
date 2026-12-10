# geraldfleischhacker.at

Website of the Austrian cabaret artist Gerald Fleischhacker. Plain static HTML, edited via
[Pages CMS](https://pagescms.org) and hosted on GitHub Pages.

- Operator: mediafly.gmbh
- Booking / editor: Grassmugg GmbH (Christoph Grassmugg)

## Structure

| Path | Purpose |
| --- | --- |
| `index.html` | Main page. Loads `inhalt.json` and `termine.json` at runtime; contains embedded fallback data for offline preview. |
| `nice-dinge.html` | Merch page, driven by `shop.json`. |
| `impressum.html`, `datenschutz.html` | Legal pages (static HTML, **not** editable in the CMS). |
| `inhalt.json` | Texts, quotes, contact details and the three main photos. |
| `termine.json` | Tour dates (`termine` list). |
| `shop.json` | Merch products; `sichtbar` toggles the navigation link. |
| `assets/` | Images. CMS uploads land here. |
| `.pages.yml` | Pages CMS configuration (editing sections and fields). |
| `scripts/` | Validation and tour date import (Python 3, standard library only). |
| `.github/workflows/` | GitHub Actions, see below. |
| `_config.yml` | GitHub Pages settings; keeps `scripts/` and this README off the public site. |
| `CNAME` | Custom domain for GitHub Pages. |

## Editing content

Log in at <https://app.pagescms.org> with a GitHub account that has write access to this repository.
Every save is a commit to `main`; GitHub Pages redeploys automatically within a few minutes.

- **Image file names** must only contain `a-z`, `A-Z`, `0-9`, `_`, `.`, `/` and `-` (no spaces, no umlauts),
  otherwise the image is not displayed.
- **Tour dates**: `datum` as `YYYY-MM-DD`, ticket links must start with `https://`.
  `status` is `ausverkauft` (sold out), `anbieter_uebersicht` (link goes to a general vendor page) or empty.
  Past dates are hidden automatically on the website.
- **Merch**: keep `sichtbar: false` until the products are final. The page is still reachable by its direct URL.

## Automations

### `validate.yml`
Runs on every push and daily. Checks the structure of `termine.json` (valid dates, HTTPS ticket links,
venue present). It does **not** check whether tickets are actually available.

### `research.yml` – automatic tour date import
Runs every 6 hours (and manually via *Actions → Run workflow*). It parses the programme calendar on
[kabarett.at](https://www.kabarett.at/programme/2331/gerald_fleischhacker-alter_nicer_mann/termine.html)
and commits new dates directly to `termine.json`, **without review**.

What it does:
- Adds future dates that have an HTTPS ticket link and are not yet listed
  (matched by date + time + city).
- Leaves all existing entries untouched. If the source cannot be fetched or parsed, nothing changes.

What it does **not** do – this must be maintained manually in the CMS:
- Remove cancelled dates.
- Update changed times (a changed time creates a duplicate entry) or changed ticket links.
- Import dates whose ticket link is missing or plain `http://`.
- Detect whether a link points to a general schedule page instead of a ticket shop.

Requires *Settings → Actions → General → Workflow permissions* set to **Read and write**.

## Local preview

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Opening `index.html` directly from disk shows the embedded fallback
data instead of the JSON files.

Run the checks locally:

```sh
python3 scripts/check_site.py
python3 scripts/test_sync.py
```

## Hosting

GitHub Pages, *Deploy from a branch*, `main` / root. The canonical address is
`www.geraldfleischhacker.at` (see `CNAME`); GitHub redirects the bare domain to it automatically.

DNS:

- `CNAME` `www`: `grassmugg.github.io`
- `A` `geraldfleischhacker.at` (for the redirect): `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`

Enable *Enforce HTTPS* in *Settings → Pages* once DNS has propagated.

## Open before going live

- [ ] Impressum: commercial register number and court, business email, VAT ID, chamber and business purpose.
- [ ] Privacy policy matching the actual setup (GitHub Pages as host, server logs).
- [ ] Confirm usage rights for all photos (Monika Fellner) and the poster.
- [ ] Ö1 press quote: verify the original source, or remove it. Audience quotes are anonymous.
- [ ] Check every ticket link in a browser; replace general vendor pages with direct event links.
- [ ] Merch: add the exact product link for the vermouth and review youth protection rules for alcohol
      advertising before setting `sichtbar: true`.
