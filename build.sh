#!/usr/bin/env bash
# Зборка сайта на серверы Cloudflare: усталёўвае Hugo і збірае сайт у тэчку public
set -euo pipefail

HUGO_VERSION=0.172.2

echo "Усталёўваю Hugo ${HUGO_VERSION}..."
mkdir -p "${HOME}/.local/hugo"
curl -sfL "https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/hugo_${HUGO_VERSION}_linux-amd64.tar.gz" \
  | tar -xz -C "${HOME}/.local/hugo"
export PATH="${HOME}/.local/hugo:${PATH}"
hugo version

echo "Збіраю сайт..."
hugo build --gc --minify
