# 21.0.6.3.39.17-1 — 2026-12-26

- Publish tested, versioned AMD64 and ARM64 images to GHCR with a shared multi-architecture manifest.
- Include ngrok agent 3.39.17; Home Assistant downloads a ready image instead of building locally.
- Rebuilds are initiated manually in GitHub Actions; configuration and TCP tunnel support are unchanged.

# 21.0.6.3.39.16-2

- Use the stable v3 download and validate the supported range (>=3.39.16, <4). This fixes builds receiving 3.39.17 on AMD64 and ARM64.

# 21.0.6.3.39.16-1 — 2026-12-26

- Rename to ngrok Client (Local); remove experimental stage metadata.
- Add Traccar GPS tracker use case (SinoTrack and TK103) to the description.
- Pin ngrok agent 3.39.16 and update the community base image to 21.0.6.
- Generate v3 config using jq, validate before startup and protect the config file.
- Preserve legacy TCP/HTTP/TLS tunnel settings, region selection and local inspector; add optional modern endpoints.
- Honor TCP remote_addr, HTTP inspect/basic authentication, and tunnel metadata.
- Use current s6 service layout. Support amd64/aarch64 (32-bit ARM not supported in this release).
