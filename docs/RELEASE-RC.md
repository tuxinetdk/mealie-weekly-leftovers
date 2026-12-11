# Build and validate Rester7 v1.3.2 RC1

Run on the development host from the Git checkout. Use a new directory for the extracted upstream source. The build reuses Mealie's frontend stage and the project's existing frontend overlay.

```bash
set -euo pipefail
repo=$PWD
build_root=$(mktemp -d /docker_data/codex-dev/mealie-r132-build.XXXXXXXX)
curl -fsSL https://codeload.github.com/mealie-recipes/mealie/tar.gz/refs/tags/v3.32.0 |
  tar -xz -C "$build_root"
root="$build_root/mealie-3.32.0"
python3 patch/apply_patch.py --root "$root" --check
python3 patch/apply_patch.py --root "$root" --apply
python3 patch/apply_patch.py --root "$root" --apply
python3 scripts/verify-patched-locales.py --root "$root"
docker build --target frontend-builder -t local/mealie-rester-frontend:3.32.0-rc1 \
  -f "$root/docker/Dockerfile" "$root"
# Replace archive path with the reviewed RC archive.
archive=/home/thomas/mealie-autofix/releases/v1.3.2-rc1/mealie-weekly-leftovers-v1.3.2-rc1.tar.gz
digest=$(sha256sum "$archive" | cut -d ' ' -f1)
docker pull ghcr.io/mealie-recipes/mealie:v3.32.0
base=$(docker image inspect --format '{{index .RepoDigests 0}}' ghcr.io/mealie-recipes/mealie:v3.32.0)
docker build --build-arg BASE_IMAGE="$base" \
  --build-arg FRONTEND_DEPS_IMAGE=local/mealie-rester-frontend:3.32.0-rc1 \
  --build-arg FRONTEND_ARTIFACT_IMAGE=local/mealie-rester-frontend:3.32.0-rc1 \
  --build-arg COMMIT=v3.32.0-rester7-v1.3.2-rc1 \
  --label tuxinet.mealie.upstream=v3.32.0 \
  --label tuxinet.mealie.rester.patch=r7-1.3.2-rc1 \
  --label "tuxinet.mealie.rester.release_sha256=$digest" \
  --label tuxinet.mealie.build_mode=frontend-overlay \
  -f "$repo/docker/Dockerfile.frontend-overlay" \
  -t local/mealie:3.32.0-rester7-1.3.2-rc1 "$root"
```

Reproduce the automated checks with the workflow in `.github/workflows/validate.yml`. Run the Bash and Python checks locally and repeat patch and frontend build on all six upstream releases. GitHub-hosted CI provides a second runner and the GitHub artifact upload.

Create the distribution from the dedicated local RC commit. The following requires a new output directory and writes the checksum outside the archive.

```bash
set -euo pipefail
mkdir /path/to/new-output
archive=/path/to/new-output/mealie-weekly-leftovers-v1.3.2-rc1.tar.gz
git archive --format=tar --prefix=mealie-weekly-leftovers-1.3.2-rc1/ HEAD | gzip -n > "$archive"
(cd "$(dirname "$archive")" && sha256sum "$(basename "$archive")" > "$(basename "$archive").sha256")
```

Use the separately reviewed Guard delivery for production preparation. Verify the installed revision and the full release checksum independently. Keep automatic activation disabled, capture a backup and test restoration before the approved change window, and preserve the previous image and backup for rollback.
