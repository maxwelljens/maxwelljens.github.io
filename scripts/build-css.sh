#!/usr/bin/env sh
# Build the Tailwind CSS bundle into assets/css/site.css.
# Uses an existing `tailwindcss` binary when available; otherwise downloads
# the standalone Tailwind CLI binary for this platform into .cache/.
set -eu

cd "$(dirname "$0")/.."

TAILWIND_VERSION="${TAILWIND_VERSION:-4.3.5}"
BIN="${TAILWIND_BIN:-}"
CACHE_DIR=".cache"
CACHE_BIN="$CACHE_DIR/tailwindcss-$TAILWIND_VERSION"

if [ -z "$BIN" ] && command -v tailwindcss >/dev/null 2>&1; then
  BIN="tailwindcss"
fi
if [ -z "$BIN" ]; then
  BIN="$CACHE_BIN"
fi

if [ ! -x "$BIN" ]; then
  mkdir -p "$CACHE_DIR"
  case "$(uname -s)-$(uname -m)" in
    Linux-x86_64)  ASSET="tailwindcss-linux-x64" ;;
    Linux-aarch64) ASSET="tailwindcss-linux-arm64" ;;
    Darwin-arm64)  ASSET="tailwindcss-macos-arm64" ;;
    Darwin-x86_64) ASSET="tailwindcss-macos-x64" ;;
    *)
      echo "Unsupported platform: $(uname -s)-$(uname -m)" >&2
      exit 1
      ;;
  esac
  URL="https://github.com/tailwindlabs/tailwindcss/releases/download/v${TAILWIND_VERSION}/${ASSET}"
  echo "Downloading Tailwind CSS v${TAILWIND_VERSION} ($ASSET)…"
  curl -fsSL -o "$BIN" "$URL"
  chmod +x "$BIN"
fi

"$BIN" --input assets/css/main.css --output assets/css/site.css --minify
