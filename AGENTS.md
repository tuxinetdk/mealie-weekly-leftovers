# Rester7 / Mealie

- This repository patches Mealie's frontend to support leftovers in the meal planner and exclude them from shopping-list additions. Leftover metadata uses the normal Mealie meal-plan API and database fields.
- The main checkout on `codex-dev` is `~/mealie-autofix/rester-v131-git`. Read `../MEALIE_ENVIRONMENT.md` before using Docker. Use `/docker_data/codex-dev` for temporary test state and `../releases/` for local artifacts. Update Guard changes have a separate delivery.
- The permanent sandbox is `../test-stack` with `compose.yaml` and `compose.v331-test.yaml`. Preserve its containers and data. For upgrade tests, copy stopped bind mounts, verify the copy and use unique names, network, ports and data directories. Use PostgreSQL 17 and keep test credentials out of logs and deliverables.
- Run `python3 -m unittest discover -s tests` and `python3 scripts/validate-locales.py`. For each CI tag, run `patch/apply_patch.py` with `--check`, then `--apply`, and run `scripts/verify-patched-locales.py` against the extracted upstream root. Verify a second application and compile the upstream frontend-builder. See `docs/RELEASE-RC.md` for commands.
- Build the candidate with upstream's pinned toolchain and a matching upstream runtime image. Record the version, image ID, archive SHA256 and all test results. Never overwrite an existing release archive. Keep the final archive hash outside the archive.
- Before release review, test clean boot, upgrade and rollback on isolated PostgreSQL and Mealie data. Back up PostgreSQL and `/app/data`, verify the dump and checksums, and prove that both can be restored. Keep pre-upgrade images available.
- Production is `192.168.2.124`. Do not log in, alter production, enable automatic updates, push, tag or publish without explicit authorization for the separate operation. Production activation requires manual approval, verified Guard and release hashes, a verified backup and a tested rollback. Never use a production webhook in tests.
- Continue transactional Guard work in `../update-guard-transactional` and keep its executable changes and archive separate from the frozen Rester7 v1.3.2 package. Use the Guard's read-only revision check from an already authorized production console.
- Verify the installed Guard revision using the deployment record in the local environment documentation. Install Guard separately under manual approval, and use the approved procedure for any Mealie upgrade.

## Required production and Git sign-off

- After both Update Guard and Mealie with Rester7 are installed and independently verified in production, follow the mandatory post-production Git synchronization in `../MEALIE_ENVIRONMENT.md`. Keep the Rester7 and Guard sources in their respective repositories.
- Under the existing release approval, commit and push the approved production fixes, release documentation, compatibility matrix and relevant regression evidence. Record the deployed versions, source revisions, release archive SHA256 values and running Docker image IDs. Review the staged diff and artifacts for secrets and production data before pushing.
- Verify the remote commits, release assets and clean worktrees against the installed production revisions before closing the update. Published tags and archives are immutable. Subsequent code changes require a new release version.
- Use `PRODUCTION VERIFIED – GIT SYNCHRONIZED` only after both production and GitHub verification pass. Keep the release open while either verification is pending.
- Validate the direct v3.31.0 to v3.33.0 upgrade and keep the published v1.3.2 package pinned to its original SHA256. Keep v3.33.0 in the compatibility matrix. See the latest review in `../MEALIE_ENVIRONMENT.md`.

- Apply the [permanent release checklist](docs/RELEASE-PROCEDURE.md), including ordinary Compose recreation, Docker daemon restart, image drift and post-production Git verification.
