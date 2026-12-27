# Configuration

Enter the ngrok authtoken in the Home Assistant app configuration. Never include a real token in shared YAML, issue reports, GitHub commits or screenshots.

Example for a Traccar server receiving GPS tracker data:

```yaml
log_level: info
auth_token: YOUR_NGROK_AUTHTOKEN
region: eu
tunnels:
  - name: tracker-one
    proto: tcp
    addr: "5002"
  - name: tracker-two
    proto: tcp
    addr: "5013"
endpoints: []
```

The sample ports are examples only; confirm the device protocol and listening ports in your Traccar installation. A port without a host is forwarded to the existing Supervisor host gateway (172.30.32.1), matching the previous local add-on. For a different service use its reachable address, e.g. `traccar:5002` or the appropriate LAN IP and port.

## Tunnel settings

- `name`: unique tunnel name.
- `proto`: tcp, http or tls.
- `addr`: forwarded port or address.
- `remote_addr`: optional reserved **TCP** host:port from your ngrok account. Without this, the public TCP address can change on reconnect. Check your ngrok plan and do not assume port persistence.
- `metadata`: optional metadata.
- `inspect`: optional HTTP inspection switch.
- `auth`: optional HTTP basic-auth entry `username:password` (password at least eight characters). Not applicable to TCP or TLS.
- `region`: choose a region, or auto for ngrok's nearest PoP.

## Modern v3 endpoints (optional)

You can also configure explicit public or internal endpoints:

```yaml
endpoints:
  - name: static-tcp
    url: tcp://REPLACE_WITH_RESERVED_ADDRESS:12345
    upstream: "5002"
    binding: public
```

Use a real reserved TCP address for a static public TCP endpoint. Do not copy the placeholder literally. For HTTP/TLS, use an appropriate URL your account supports. Legacy tunnels remain available in the v3 configuration to preserve dynamic TCP assignments and the existing tunnel API.

## Inspector and migration

The inspector listens on port 4040 inside the container. The default host port is also 4040. If an existing installation still uses 4041, set the host port for `4040/tcp` to `4040` in the app's Network settings, save and restart the app. Stop any previous instance using port 4040 first. Never expose the inspector/API to the internet; restrict access to your trusted LAN or disable the mapping.

For a local update, back up your options and keep the directory and slug `ngrok_latest`. Replace source files with the new version and rebuild. For a GitHub installation, Home Assistant downloads the versioned prebuilt image from GHCR (no local build). It uses a different repository-prefixed slug, so it is a separate add-on. Copy existing options securely using the UI, stop the old add-on before starting the new one, and verify both tracker connections. Do not uninstall the original until the new instance works. Public TCP endpoints without reserved addresses can change during restart; trackers must connect to the current address. If validation or connectivity fails, stop the new add-on and restart the original.

TCP exposure is intentional for GPS reporting. Only expose the required Traccar listener ports, keep Traccar updated, and restrict access where the device and ngrok plan permit.
