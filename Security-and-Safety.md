# Security and Safety

| Workflow | Authority |
| --- | --- |
| Classic one-shot and interactive | Submit operator-provided scripts through `printer.gcode.script` using the connection's Moonraker authority. Commands can move or heat the machine or otherwise change its state. |
| Classic follow | Receive new shared console broadcasts without sending G-code. |
| Classic observation | Read bounded history and live responses with `--observe`. The history is best effort and shared across clients. |
| Afterimage capture | Read four selected runtime fields through one object query. |
| Afterimage comparison | Read two explicitly supplied local files and compare them offline. |
| PHASEGLASS | Read selected connection, lifecycle, history, catalog and printer status data. Its subscription updates the observer's view. There is no path to execute G-code, operate remote files or services, or change machine settings. |

Use independent machine protection appropriate to the printer. PHASEGLASS has no emergency-stop or thermal-control authority. Classic script execution uses the normal G-code queue, where work already in progress can delay a command. A matching RPC reply confirms an RPC outcome. Physical motions, heater behavior and the effects of individual lines need their own evidence. If the client loses a reply after submission, use independent state checks before deciding whether to reissue a command.

Telemetry is reported upstream data. A plausible temperature says nothing by itself about calibration, wiring integrity or a machine's safety. The PHASEGLASS provider admits a bounded set of supported entities and fields. Discovery, catalog entries, and a reported commanded tool identity do not establish a complete configuration, physical attachment or readiness.

Use [Authentication and TLS](Authentication-and-TLS) and keep the endpoint under trusted administration. Read-only mode constrains the client. It does not narrow the permission granted by the same Moonraker credential to another client. Shared console data, command excerpts, and job filenames can contain private information. Keep captures local until reviewed and sanitized.

[Moonraker printer API](https://moonraker.readthedocs.io/en/latest/external_api/printer/) · [PHASEGLASS](PHASEGLASS)
