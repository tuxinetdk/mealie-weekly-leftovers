# Mealie Weekly Leftovers ♻️

A community patch for [Mealie](https://github.com/mealie-recipes/mealie) that adds a first-class **Weekly Leftovers** workflow to the Meal Planner.

Default language: **Danish (`da-DK`)**  
Fallback language: **English (`en-US`)**

> This is an independent community project and is not an official Mealie feature.

## What it adds

Meal Planner gets three creation modes:

- **Recipe**
- **Leftovers / Rester**
- **Note**

For a leftovers entry you choose one destination day, select one or more earlier meal-plan days, optionally write a note, and save one special recipe entry.

Example:

```text
Wednesday
♻ Weekly Leftovers

From:
✓ Monday — Spaghetti Bolognese
✓ Tuesday — Homemade pizza

Note:
There is also salad and bread left.
```

The project automatically creates the special recipe (`Rester fra Ugen` by default) the first time it is needed. It has no ingredients.

## Shopping lists

The Meal Planner excludes leftover entries from both day and whole-plan shopping-list additions. Ordinary entries for the source recipes remain eligible.

## Languages

Translations live in [`locales/`](locales/) as plain JSON.

Bundled:

- `da-DK.json`
- `en-US.json`
- `en-GB.json`

To add a language:

1. Copy `locales/TEMPLATE.json` to the Mealie locale name, for example `de-DE.json`.
2. Translate the values, not the keys.
3. Run:

```bash
python3 scripts/validate-locales.py
```

No Python changes are required.

Every locale shipped by Mealie receives the Rester7 strings. Danish and English use their provided translations; other languages automatically use English strings until a matching JSON file is added to `locales/`. Weekday names follow the active Mealie locale through `Intl.DateTimeFormat`. The GitHub Actions compatibility matrix validates translation coverage.

## Special recipe name

`config/default.json` controls the default/fallback locale and optional recipe name.

```json
{
  "default_locale": "da-DK",
  "fallback_locale": "en-US",
  "recipe_name": null
}
```

When `recipe_name` is `null`, the special recipe name is taken from the default locale's `leftovers-week-recipe` string.

## Fast Docker builds

Weekly Leftovers changes frontend code only, so the Update Guard normally uses a cached frontend-overlay build.

The build system auto-detects the upstream frontend package manager:

- `yarn.lock` → Yarn
- `pnpm-lock.yaml` → pnpm

If Fast Build fails **after the Weekly Leftovers compatibility check has passed**, the guard automatically retries with Mealie's official full Docker build. The running Mealie container stays online during both build attempts.

Patch compatibility, application, or candidate build failures block activation.

The official backend, Python environment, OS packages, healthcheck and entrypoint are retained when the fast overlay succeeds.

## Automatic Mealie updates

The included Update Guard checks the latest stable Mealie release hourly.

When a newer stable release exists it:

1. keeps the current Mealie online;
2. downloads the new source;
3. verifies patch compatibility;
4. builds the patched candidate image;
5. only if that succeeds, creates a verified backup;
6. switches to the new image;
7. waits for Docker health;
8. rolls back automatically if activation fails.

Major-version changes and release notes that explicitly require a manual/breaking migration are blocked for review.

## Install

Prerequisites:

- Docker + Docker Compose v2
- Mealie pinned with an exact `MEALIE_VERSION=vX.Y.Z` in `.env`
- PostgreSQL container named `mealie-postgres`
- Linux with systemd for the supplied automatic timers

```bash
chmod +x scripts/install.sh
sudo ./scripts/install.sh
```

Existing installations can be upgraded in place without restarting Mealie:

```bash
chmod +x scripts/upgrade.sh
sudo ./scripts/upgrade.sh
```

The commands above configure the bundled Guard. For an existing managed Mealie installation, verify the installed Guard and use the separately reviewed upgrade procedure whose approval and rollback steps match that installation.

Then test:

```bash
sudo mealie-update-guard dry-run
sudo mealie-update-guard backup
sudo mealie-update-guard install-leftovers
sudo mealie-update-guard status
```

`install-rester` remains an alias for compatibility with early development builds.

## Compatibility

Rester7 v1.3.2 supports:

- Mealie v3.23.1 (Yarn)
- Mealie v3.24.0 (pnpm)
- Mealie v3.29.0 (pnpm)
- Mealie v3.30.0 (pnpm)
- Mealie v3.31.0 (pnpm)
- Mealie v3.32.0 (pnpm)
- Mealie v3.33.0 (pnpm), tested using the published Rester7 v1.3.2 archive

### Mealie v3.32.0

Rester7 preserves the saved order of meals while filtering leftovers from shopping-list additions. The patch can be applied repeatedly without additional changes.

The validation workflow checks patch application, translations, and frontend compilation across the seven listed releases.

### Deployment warning

The candidate was tested on a fresh PostgreSQL 17 installation and on an isolated copy upgraded from Mealie v3.31.0. Production deployment requires a separately approved upgrade plan, a verified backup and a verified installed Guard revision.

The patcher remains fail-closed if upstream source
anchors change.

## Legacy compatibility

Entries created by early TuxiNet development builds are still recognized:

- `tuxinet:mealplan:leftovers-week:v3|`
- `tuxinet:mealplan:leftover:v1|`

New entries use:

```text
mealie-weekly-leftovers:v1|
```

## Manual patch check

```bash
python3 patch/apply_patch.py \
  --root /path/to/mealie-source \
  --config config/default.json \
  --locales locales \
  --check
```

## License

MIT. See [LICENSE](LICENSE).
