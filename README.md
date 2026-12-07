# PartLab 9.0 — Palette correction

Updated main dark and light themes, palette swatches, and embedded and standalone IT Mechanic to #292929, #400000, #630000, #D19D00, #CFCFCF. Other neutral shades and semantic status colors are unchanged for readability. No catalog, storage, shopping, game, or compatibility logic was intentionally changed.

---

# PartLab 8.0 — Palette update

Updated dark and light interface themes and the embedded/standalone IT Mechanic UI to the requested palette: #303030, #700000, #A80000, #D19D00, #CFCFCF. Neutral surface shades and diagnostic status colors are retained for readability. Hardware illustrations retain their original colors. Catalog data, IDs, storage keys, automatic downloader, shopping, builds and game logic are unchanged. See previous release documentation below.

---

# PartLab 7.0 — Connected hardware library

Open `index.html` in a browser. The page starts in Parts Library with **542 bundled records**, including 108 additional selected rows from the public docyx PC Part Dataset (12 rows each across CPU, GPU, motherboard, memory, case fan, internal storage, power supply, case and CPU cooler). The starter rows include selected published fields, not independent manufacturer verification. See `catalog-starter.json` for the precise records and IDs. Some products overlap older reference/family entries; variants are not necessarily unique models. Legacy archive records remain included.

## Automatic full catalog

No manual import is needed when online. At startup, PartLab restores cached categories, then downloads missing category JSON files from the same public source as earlier releases. The catalog banner reports successful categories, actual loaded record counts, failures and cache limitations. New records populate the normal library, comparison pages, shopping links and PC builds. Select **Load remaining categories** to retry failures; when all 25 categories are complete, the button refreshes the source. Published catalog availability is not live store availability. The source repository reports 66,778 records as of July 2025, including accessories, but that is not a guaranteed normalized record count or a claim that every PC part exists in the source.

Source: https://github.com/docyx/pc-part-dataset — public JSON category files. Initial starter fields were retrieved from the source via a repository connection. Full-source deterministic IDs are retained so downloading the complete rows enriches the starter records without breaking build selections or price quotes. Missing data stays missing. The existing per-field manufacturer verification and lifecycle labels are preserved; imported rows are catalog-sourced only. Imported GPU, memory, storage and PSU names include model/capacity/spec distinctions for more useful shopping searches.

## Offline full catalog alternative

If browser fetch fails, run `python download_catalog.py --embed` (Windows: `py download_catalog.py --embed`) on a computer with internet access. This writes `partlab-bulk.json` and `PartLab-full.html` with the successful source categories embedded in the page itself. Open the full HTML directly; no import step is needed. The script reports failed categories rather than claiming success. Use a consistent browser origin or back up your existing workspace before moving to the full page. The download script is not required for normal automatic loading.

## Limitations

The working environment cannot transfer the complete upstream archive directly into the delivered ZIP. The 108 additional records are bundled; automatic download of the remaining categories requires internet access. Actual remote network access and browser storage persistence cannot be verified in this environment. Chromium tests use simulated network data only; test fixtures are not included in the delivered library. The source count is not independently verified hardware specifications. Every PC component ever produced cannot be guaranteed to be present. The previous color palette, shopping destinations, build compatibility checker, PC tabs, lists and integrated IT Mechanic are retained.

---

# PartLab 6.0 — Hardware archive, international shopping & IT Mechanic

Open `index.html` in a browser. The game is embedded in the HTML itself, so no additional dependencies are required. The included `it-mechanic.html` is also playable independently. PartLab retains the black/red/gold/white palette, per-PC tabs, comparison lists, hardware evidence and compatibility validation.

## New shopping destinations

**Offers / prices** now opens 16 destinations: Skroutz, BestPrice, Newegg (US), Amazon (DE and US), eBay (US and DE), Megekko, Alternate NL, Azerty, Micro Center, B&H, Caseking, Marktplaats, Tweakers Pricewatch and Geizhals. Direct search routes are used where known; other destinations use a clearly labeled Google site-restricted search. A model-matched Newegg Ryzen 7 9800X3D listing was added, alongside previous marketplace links. All components, including imported and custom parts, receive search links. Archive cards prioritize resale destinations. A search link or matched listing does not establish current stock, price, shipping or condition. No live price or stock API is included. Saved prices must be entered as EUR; users must convert other currencies themselves. Totals can mix used and new quotes, and exclude shipping/taxes unless you enter them. Confirm seller and exact SKU; used PSU or other safety-critical purchases deserve particular care.

## Hardware archive

434 bundled entries (103 archive records added in this release), with 300 additional source-linked specification fields. Some archive entries have model identity only, not verified specifications. `archive-records.json` contains the added archive data and its source URLs. `checked-specifications.csv` includes the old and newly checked fields. In Parts library use the Hardware lifecycle filter to show historical and/or manufacturer-discontinued hardware. Historical means an older product documented in an archive, not that it is no longer sold. Discontinued is applied when a manufacturer discontinued page identifies it. Neither indicates live retailer stock. No historical benchmark values or watts are inferred from unrelated benchmarks; missing data remains missing. Reference GPU dimensions and power may not match partner-board variants. The new archive includes Intel Sandy Bridge and later models, first-generation Ryzen, NVIDIA Kepler/Maxwell/Pascal models, an AMD Radeon HD model, Kingston DDR3 kits, older Noctua fans, MSI/ASUS motherboards, Seasonic PSUs, Samsung SATA SSDs and Fractal Design's Define R5. Source links are per field or per model for identity-only records. The existing 25-category public catalog importer remains available; it imports records regardless of price field or stock. Its advertised upstream count is not bundled and is not an independent verification claim. Raw downloads are still blocked here. No claim is made of exhaustive worldwide hardware coverage.

## IT Mechanic training

Choose **IT Mechanic** in the sidebar. The original eight-mission simulator is integrated into the site, with its own tools, inspection, repair, score and verification. The game stays mounted when switching between PartLab pages, preserving the active session. It uses simulated measurements only and cannot affect the real PC. The standalone/new-tab game is a separate session. The embedded UI uses the PartLab theme, with the original component diagram colors retained for readability. Completed missions use the game's existing browser-storage key where supported. Game inventory and scores are separate from the PC builder; no arbitrary hardware-library part can be physically installed in the simulator yet.

## Tests and limitations

Chromium content-loading tests passed for 434 records, 103 archive records, 16 retailer quote forms, lifecycle filtering, source links, URL host validation, EUR quote storage, build cost, compatibility report, embedded repair and verification, preservation of game state while switching pages, and mobile width. Test quotes were fixture values only, not bundled. Browser navigation to a local HTTP server was blocked, so actual browser storage persistence, file-origin behavior, external store navigation and live catalog downloads remain unverified. Keep a backup of your old workspace and replace the old HTML at its original path/origin to maximize the chance of preserving local data. The old version history follows; earlier statistics and retailer counts refer to those versions, not this release.

---

# PartLab 5.0 — Build compatibility & black/red/gold design

Open `index.html` in a browser. The palette is #000000, #470000, #720000, #FFBE4E and #FFFFFF, with tinted neutrals and semantic status colors for contrast. Dark and light modes are retained.

## Build validation

Select **My PCs** to see a live compatibility report for the active build. Each rule is labeled Pass, Conflict, Caution or Not checked. A pass refers only to the specific rule and input data. The report is recomputed whenever parts or quantities change. In the library, **Check fit** previews the selected part against the current PC (a replacement for single-component categories or an extra unit otherwise). Adding a part which introduces a new conflict requires confirmation. You can still save experimental builds.

Checks cover CPU sockets, supplied CPU support lists, RAM generation/form/capacity/module count, RAM speed and mixing cautions, motherboard and PSU case fit, GPU length/thickness, CPU cooler socket and height, radiator size, fan size and mounts, storage slots and bays, rough power budgets, recommended PSU capacity and native GPU power connector counts. Additional fields can be provided through Custom part or imported PartLab-format JSON; the fields appear in the component Details view. Fields are not automatically filled with guesses. For example, `boardSupport: "ATX,mATX,ITX"`, `fanSupport: "120,140"`, `socketSupport: "AM4,AM5"`, `gpuPowerPlugs: "2x8-pin"`, `moduleCount: 2`, `driveForm: "M.2"`. Lists should be complete and source-supported. GPU connector checks count native connectors, not adapters. A matching socket does not verify BIOS support. Combined radiator/GPU/fan clearances, shared mounting positions, PCIe lanes, QVL, and cable ratings require manual verification. The power budget uses rated limits plus a rough 100 W allowance, not actual power measurements; TDP is not substituted for max CPU power. No guarantee of physical fit, successful boot, or electrical safety is made. Imported and user-entered records retain their evidence labels; no new manufacturer facts were verified in this release.

## Test coverage and limitations

Chromium checks passed for the live report, 16 deliberate fixture conflicts, unknown BIOS data, memory match, PSU recommendation caution, library previews, add-anyway confirmation and cancellation, existing marketplace buttons, dark/light theme switching, and mobile overflow. Synthetic fixtures were only used in tests, not included in the catalog. An attempted intercepted HTTPS navigation was blocked by the browser environment. Tests used simulated localStorage; actual persistence across reloads, direct file-origin behavior, cross-version migration and live catalog/marketplace networking remain unverified. The existing workspace storage key and catalog cache are retained; back up your old workspace and replace the old HTML at its original path/origin if you want to keep local data. Full catalog download, live stock/prices, and independent verification of every part remain subject to the limitations described below.

---

# PartLab 4.0 — shopping library

Open `index.html` in a browser. No installation or API key required for marketplace links.

## Shopping links

Every built-in, imported and custom part receives Skroutz and BestPrice links. For the ten main hardware categories BestPrice opens a category search with the model as a query. Other categories use a Google search restricted to bestprice.gr. Skroutz uses its public search URL. Searches are not proof that a product is sold. Seven direct listing links on four matching models were found in indexed marketplace search results on 2026-12-05; check the variant, stock, price and delivery on the destination page. No scraping, live pricing, automatic stock checks or affiliate tracking is included.

Direct listing evidence is embedded in the `discoveredListings` mapping in index.html, separately from specification evidence. Entries include the Ryzen 7 9800X3D (boxed), Samsung 990 PRO 2TB (no heatsink), Noctua NH-U12A (standard) and ARCTIC P12 PWM PST (black single fan).

Choose **Offers / prices** to save an observed EUR unit price and a marketplace HTTPS URL. Quotes are manually supplied, time-stamped, and stored with the existing workspace. The lowest saved quote is used for each line in a PC's shopping estimate, multiplied by quantity. Unpriced parts are omitted from the estimate and coverage is displayed. Shipping is excluded. These are not live prices or recommendations. Use Remove quote to delete a saved price. Existing workspace storage keys are preserved, but separate local files may have separate storage depending on browser behavior; export/import the workspace or replace the previous index.html after making a backup.

## Testing

Chromium tests using page content and simulated localStorage passed: library links, direct listings, quote save and minimum selection, build totals, shortlist links, category links, encoded model queries, rejection of off-domain quote URLs, and bulk-import links. Actual live outbound navigation, stock, and browser restart persistence were not tested due to environment restrictions. The full upstream catalog still needs to be downloaded on your computer as described below.

---

# PartLab 3.0 — evidence library

Open `index.html` in a current desktop browser. No npm dependencies, accounts or API keys. Your olive-green theme, PC tabs, comparison lists, basic compatibility checks and CSV exports are retained. The app preserves v2's workspace storage key; browsers may isolate local file storage by path, so copying the new file into the old site's directory at the same path or serving both at the same HTTP origin is recommended if you want to retain old builds. Export a backup before replacing anything.

## Expand to the large public catalog

1. Open PartLab and select **Parts library → Expand full catalog → Download all categories**.
2. The browser requests the 25 published JSON category files from the [docyx PC Part Dataset](https://github.com/docyx/pc-part-dataset). Its README reports 66,778 parts across all categories, updated July 23, 2025. This is the publisher's reported count, not the number bundled here or a guarantee of how many unique normalized records will import. It includes accessories and peripherals, not just core hardware.
3. Successful downloads are imported into the library and cached via IndexedDB when the browser permits storage. Failures are reported and can be retried. Search across the library, open details, add to individual PCs or independent comparison lists. Large category charts/tables are paginated (200 records per page); CSV exports the full filtered category.
4. If browser fetch is blocked, run `python download_catalog.py` (or `py download_catalog.py` on Windows with Python installed), then select the generated `partlab-bulk.json` via the same **Expand full catalog** dialog. You can also import original category files such as `case-fan.json`. Internet access is required for downloading the data; no network access is required to use cached data afterwards. You may instead download original JSON files from the repository manually.

For more reliable persistence, serve the folder locally using `python -m http.server 8000`, then open `http://localhost:8000`. Keep the same URL/origin for future sessions. If browser storage is blocked, the catalog is available for that session only. Retain the downloaded bulk file as a backup. Catalog records use deterministic identifiers derived from source fields (excluding prices); revised spec/color variants may be separate rows. Re-imports skip identical IDs and retain previous variants in cache to avoid breaking saved selections. The catalog is not deduplicated against every bundled product family because family names are not reliable exact SKU identifiers.

## Evidence levels

- **Checked specifications:** selected fields compared against a published manufacturer page or a named secondary specification table on Dec 5, 2026. Other fields from earlier releases are explicitly *not rechecked* in details. This is source checking, not independent laboratory measurement. `checked-specifications.csv` contains the exact checked fields and links.
- **Catalog sourced:** records normalized from the public bulk dataset schema. These are third-party published specifications, not independently verified measurements. Local files are accepted as supplied, not authenticated. Product name, original raw fields and source category URL are shown. Manufacturer inference is based on name prefix and can be unspecified. Catalog entries may be incomplete, stale or wrong.
- **Previously linked:** older bundled records with source links that were not rechecked during this update.
- **Unverified / illustrative:** older model-name records and generic RAM profiles. They are retained for existing builds, not presented as validated retail specifications.
- **User supplied:** custom entries, not checked by PartLab.

The library evidence dropdown filters those levels. Missing fields are shown as dashes. The source link for a checked record is not an assertion that all fields were checked: the Details panel gives per-field evidence. Existing benchmark data retains its historical source; no new FPS, measured watts or synthetic scores are fabricated. Fan RPM, airflow and noise ranges from bulk data use the published upper endpoint; these are not noise-normalized tests. Fan airflow converted from m³/h uses 0.58857777 CFM per m³/h. CPU TDP does not imply max or actual power. DDR speed is represented as MT/s, real clock is half that rate, calculated CAS delay is 2000×CL/MT/s, and dual-channel bandwidth is theoretical, not measured. Bulk RAM module count × size gives kit capacity. Decimal GB/1000 yields TB for drives. GPU chip reference ratings may differ from specific board partner products. Case compatibility requires independent checks for exact clearances, fan/radiator configurations and board support.

## Sources and licenses

- NVIDIA official GPU comparison, https://www.nvidia.com/en-us/geforce/graphics-cards/compare/
- AMD official CPU launch tables and GPU specification table, https://www.amd.com/en/products/specifications/graphics.html
- Samsung 990 EVO Plus specifications, https://news.samsung.com/global/samsung-launches-990-evo-plus-ssd-with-best-in-class-performance-speeds-supported-by-pcie-4-0
- MSI motherboard specifications, Kingston part search, Seasonic PSU product pages and Fractal Design case specifications, linked on individual records.
- HWCooling published manufacturer specification comparison and PC Tinker fan catalog: secondary sources, not same-protocol lab measurements.
- Docyx PC Part Dataset: https://github.com/docyx/pc-part-dataset, field mapping reference https://github.com/docyx/pc-part-dataset/blob/main/API.md. Repository states MIT license; original third-party catalog data may have separate rights. The full upstream dataset is not redistributed in this ZIP; downloader requests published JSON files, not a scraper. Review source terms before commercial redistribution.
- Earlier data adapted from **TechFuelHQ PC Builder Parts Dataset (CC BY 4.0)**, https://techfuelhq.com/tools/pc-builder/ and https://github.com/iBlessi/pc-builder-parts. License https://creativecommons.org/licenses/by/4.0/. Changes include field normalization, conversion of storage units, and computed metrics. Historical benchmark source links remain in the application.

## What was tested and limitations

The embedded website was loaded into Chromium via HTML content because direct browser navigation is blocked in this environment. Evidence filter, per-field links, sample catalog import, normalization, build selection, shortlist serialization (mocked local storage), and chart pagination were exercised. Tests use synthetic records solely in the test session; they are not shipped in the catalog. Direct upstream downloads failed in this environment (DNS/network restrictions); actual live sync, real browser storage persistence and browser-specific file-origin behavior remain unverified. No hosted deployment. No claim that every PC component exists in the source catalog or that all bulk fields are independently verified. Modern products after the source snapshot may be missing; manual source checks cover selected records only.

Additional test results: the bundled library has 331 entries, 113 with at least one newly checked field (364 field/source records), 72 previously linked and 146 unverified/illustrative. A mocked fetch exercised all 25 category-download calls. A 66,778-row synthetic stress test successfully loaded and searched the library in Chromium; those test rows were not shipped. The network transfer itself and IndexedDB persistence were not verified.

# PartLab 10.0 update
Cloud accounts, private workspace syncing and refresh-aware automatic catalog loading are implemented in `cloud.js`, `cloud-config.js`, `cloud-schema.sql` and the main page. Start with **CLOUD-SETUP.md** for deployment and testing instructions. Cloud credentials are intentionally blank and guest mode remains available. The v9 palette and game are retained. The catalog is source-linked, not fully individually verified. See the setup guide for live-service limitations and public-launch requirements.
