# 21.0.6.3.39.16-1 — 2026-12-26

- Rename to ngrok Client (Local); remove experimental stage metadata.
- Add Traccar GPS tracker use case (SinoTrack and TK103) to the description.
- Pin ngrok agent 3.39.16 and update the community base image to 21.0.6.
- Generate v3 config using jq, validate before startup and protect the config file.
- Preserve legacy TCP/HTTP/TLS tunnel settings, region selection and local inspector; add optional modern endpoints.
- Honor TCP remote_addr, HTTP inspect/basic authentication, and tunnel metadata.
- Use current s6 service layout. Support amd64/aarch64 (32-bit ARM not supported in this release).
