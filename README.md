# Enterprise Network Security
Multi-site network design and a runnable IPv4 ACL policy validator inspired by Cisco networking coursework.

```mermaid
flowchart LR
  G[Guest LAN] --> HQ[HQ router]
  S[Staff LAN] --> HQ
  M[Management LAN] --> HQ
  B[Branch LAN] --> BR[Branch router]
  BR -. proposed GRE / routed transport .-> HQ
  HQ --> ACL[Server-facing ACL]
  ACL --> SV[Server LAN]
```

## Verify the policy
```sh
python validate.py config/topology.json
python -m unittest -v
```
Expected: staff HTTPS, branch HTTPS and management SSH permitted; guest access and staff SSH denied. The model evaluates ordered first-match rules with an implicit deny and checks for overlapping CIDRs.

- [Address plan and routing design](config/topology.json)
- [Equivalent illustrative IOS ACL](config/server-acl.ios)
- [Packet Tracer build and verification plan](docs/lab.md)

This is new AI-assisted reconstruction, not an original Packet Tracer submission. The Python model tests stateless intended ACL behavior only, not routing, reverse traffic, TCP state, or Cisco emulation. Live routing and IOS validation are pending.
