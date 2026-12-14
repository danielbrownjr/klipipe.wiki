# Authentication and TLS

Moonraker can trust an incoming client according to its authorization configuration. A protected session uses one existing credential. Set `MOONRAKER_API_KEY` for the `X-Api-Key` header or `MOONRAKER_ACCESS_TOKEN` for an `Authorization: Bearer` header. Klipipe expects an already issued key or JWT. It handles neither login nor automatic token renewal. Clear the other variable before switching methods.

Run `bash` first if your current shell is zsh, then paste the example into that Bash session. It prompts silently and passes the key to a single local `klip` process. Run it outside shell tracing and substitute your real TLS endpoint.

```bash
(
  unset MOONRAKER_ACCESS_TOKEN
  IFS= read -r -s -p 'Moonraker API key: ' MOONRAKER_API_KEY || exit 1
  [[ -n "$MOONRAKER_API_KEY" ]] || exit 1
  printf '\n' >&2
  MOONRAKER_API_KEY="$MOONRAKER_API_KEY" \
    klip --url wss://printer.example.net/moonraker/websocket --follow
)
```

Use `wss://` for credentials sent over the network. Python verifies the server certificate and hostname. For a private CA, point `SSL_CERT_FILE` to a trusted CA bundle available to the process. Keep the URL hostname consistent with the certificate.

Literal loopback addresses such as `127.0.0.1` and `::1` can carry credentials over `ws://` in cleartext to a local listener. Hostnames, including `localhost`, are outside that exception. Classic's `--allow-insecure-auth` explicitly permits cleartext credentials and attempts to warn before connecting. Prefer verified TLS for remote access. PHASEGLASS requires TLS for remote authenticated connections and offers no cleartext override.

Protect process environments and captured output. Klipipe masks the configured credential in covered console and RPC output, but other secrets or private printer data can still appear. A Moonraker credential may authorize actions through other clients as well as through Classic.

[Moonraker authorization](https://moonraker.readthedocs.io/en/latest/external_api/authorization/) · [Security and Safety](Security-and-Safety)
