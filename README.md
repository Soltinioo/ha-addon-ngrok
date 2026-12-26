# ngrok Client (Local)

An unofficial Home Assistant app for opening ngrok public TCP tunnels for Traccar GPS tracking servers, including trackers such as SinoTrack and TK103, and for forwarding HTTP/TLS services.

- Stable ngrok v3 agent (minimum 3.39.16) and community base image 21.0.6.
- Existing tunnel settings work with the v3 agent configuration; modern named endpoints are also supported.
- Configuration is generated using jq and checked before ngrok starts.
- Local inspector and agent API (optional, trusted LAN only).
- Supports amd64 and aarch64.

## Install from GitHub

In Home Assistant, go to **Settings → Apps → App store → Repositories**, and add:

```
https://github.com/Soltinioo/ha-addon-ngrok
```

Install **ngrok Client (Local)**. See [documentation](ngrok_latest/DOCS.md) for configuration and migration.

## Updates

The image downloads the stable v3 agent at build time. The exact patch version can vary between builds. Check the startup log for the installed version. Restarting the app does not download a new agent.

## Credits and license

Derived from the MIT-licensed [pssc/ha-addon-ngrok](https://github.com/pssc/ha-addon-ngrok), originally by Dylan Hasler. The existing license is retained. The official ngrok agent is downloaded at build time and is subject to ngrok's own terms and license. This is not an official ngrok, Traccar, SinoTrack or TK103 product.

See [LICENSE](LICENSE).
