# Changelog

## Published v1.3.2 compatibility follow-up

- Validate the unchanged Rester7 v1.3.2 archive on Mealie v3.33.0 with PostgreSQL 17 and keep v3.33.0 in CI.
- Record the Guard deployment, rollback, persistence and verification procedure in the release documentation.
- Allow publication from an exact, reviewed main source tree after squash merge. Keep previously published tags and assets immutable.

## 1.3.2 - Rester7 / Mealie v3.32.0

- Support Mealie v3.32.0's ordered day sections and keep leftovers out of day and week shopping-list additions.
- Keep support for earlier Mealie releases and retain the existing leftover data format and translations.
- Make repeated application of the v3.31/v3.32 patch leave the source unchanged.
- Add v3.32.0 to the compatibility matrix and cover the layout anchors with regression tests.
- Validate the candidate with upstream's pinned Node and pnpm toolchain, PostgreSQL 17 and browser tests.

## 1.3.1 - Rester7 / Mealie v3.31.0

- Added compatibility with Mealie v3.31.0.
- Adapted meal-plan types and frontend markup.
- Updated the pnpm dependency builder for upstream pnpm 12.18.0.
- Added deterministic formatting rules for the v3.31.0 patch.
- Fixed handling of missing legacy leftover source dates.
- Preserved compatibility with earlier supported Mealie versions.
- Passed frontend build and ESLint validation.
- Confirmed zero additional TypeScript diagnostics compared with upstream.
- Passed 7/7 functional checks on the PostgreSQL test environment.
- Preserved all 13 existing test recipes after upgrading from v3.30.0.


## Unreleased - Rester7 / Mealie v3.30.0

- Added English Rester7 fallback to every upstream Mealie locale, and CI locale coverage checks.

- Added Mealie v3.30.0 compatibility.
- Introduced a dedicated v3.30.0 patch implementation.
- Updated planner and shopping-list integration.
- Adapted the meal-plan dialog to whole-week support.
- Preserved previous Mealie compatibility.
- Extended CI tests to v3.30.0.
- Updated GitHub Actions checkout to v7.
- All five GitHub Actions jobs passed.
- Production deployment and live functional testing pending.

## 1.2.0 - Rester7 / Mealie v3.29.0

- Added Rester7 patch compatibility for Mealie v3.29.0.
- Preserved recipe scaling when creating and editing meal plan entries.
- Excluded leftovers from day-level and bulk shopping-list additions.
- Preserved legacy Mealie patch compatibility.
- Extended GitHub Actions compatibility matrix to Mealie v3.29.0.
- No changes to production installations.

## 1.1.0

- Added Mealie v3.24.0 compatibility for the refactored Meal Planner entry dialog.
- Added structural patch dispatch for Mealie v3.23.x and v3.24+ layouts.
- Added Yarn/pnpm auto-detection for Fast Build.
- Added automatic Fast Build → Full Build fallback while production stays online.
- Added persistent candidate build logs and detailed build-failure stages.
- Fixed Discord messages that displayed literal `\n` instead of line breaks.
- CI now validates and compiles the patch against Mealie v3.23.1 and v3.24.0.
- Added a non-destructive `scripts/upgrade.sh` for existing installations.
- Increased automatic update service timeout to 60 minutes for Full Build fallback.

## 1.0.0

- Weekly Leftovers mode in Meal Planner.
- Select multiple earlier source days.
- "Select the whole week" shortcut.
- Optional note.
- One special no-ingredient recipe for leftovers.
- Exclusion from bulk shopping-list addition.
- Danish and English translations as external JSON files.
- Translation template and validator.
- Fast frontend-overlay Docker builds.
- Automatic stable Mealie release checks.
- Verified backup, health check, diagnostics, and rollback.
- Legacy compatibility with early TuxiNet Rester metadata.

## v1.0.0

- Added GitHub Issue Forms for bug reports, feature requests, and translations.
- Added Pull Request template with validation, translation, compatibility, and safety checks.
- Expanded translation contribution documentation while keeping `locales/TEMPLATE.json` directly copyable.
