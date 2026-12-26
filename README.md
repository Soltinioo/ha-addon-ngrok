# ngrok Client (Local)

An unofficial Home Assistant app for opening ngrok public TCP tunnels for Traccar GPS tracking servers, including trackers such as SinoTrack and TK103, and for forwarding HTTP/TLS services.

- Prebuilt ngrok v3 agent 3.39.17 and community base image 21.0.6.
- Existing tunnel settings work with the v3 agent configuration; modern named endpoints are also supported.
- Configuration is generated using jq and checked before ngrok starts.
- Local inspector and agent API (optional, trusted LAN only).
- Supports amd64 and aarch64.

## Install from GitHub

In Home Assistant, go to **Settings → Apps → App store → Repositories**, and add:

```
https://github.com/Soltinioo/ha-addon-ngrok
```

Install **ngrok Client (Local)**. Home Assistant downloads the matching prebuilt AMD64 or ARM64 image from GHCR instead of building it locally. See [documentation](ngrok_latest/DOCS.md) for configuration and migration.

## Updates

The released image is fixed to a version tag; installation and restart do not build or update the agent. Current image: `ghcr.io/soltinioo/ha-addon-ngrok:21.0.6.3.39.17-1`.

Maintainers: run [Publish ngrok images](https://github.com/Soltinioo/ha-addon-ngrok/actions/workflows/publish.yml) manually with a new release tag and the exact expected stable ngrok agent version. The build checks both platforms and the TCP configuration before publishing a shared multi-platform manifest. After the anonymous pull checks pass, update `ngrok_latest/config.json` to the new version and update the changelog. Do not reuse a published release tag. The `Verify public ngrok images` workflow can also be run manually without rebuilding.

## Credits and license

Derived from the MIT-licensed [pssc/ha-addon-ngrok](https://github.com/pssc/ha-addon-ngrok), originally by Dylan Hasler. The existing license is retained. The official ngrok agent is downloaded at build time and is subject to ngrok's own terms and license. This is not an official ngrok, Traccar, SinoTrack or TK103 product.

See [LICENSE](LICENSE).
