# Migration and compatibility

PRISMA's canonical source is the [public repository](https://github.com/luahelenammc/PRISMA), with [PRISMA.md](../PRISMA.md) as the method authority. Version `0.3.0-rc.1` is now on public `main`; it is not separately tagged. The `v0.1.0-rc.1` tag remains the historical first release.

## Compatibility

Version 0.3.0-rc.1 adds optional Adaptive Functional Commissions around bounded missions. It preserves the existing seven modes and the `reference.gate` API. Consumers that do not use commissions can continue with the existing direct or mode-based workflow; no migration is required. The commission reference gate is additive and checks caller-supplied state only. It does not verify real consent, tools, execution, or remote readback.

## Distribution and downstream links

Use the current public repository files and checked-in deterministic ZIPs as the source for 0.3.0-rc.1. The `v0.1.0-rc.1` tag and its archive are historical, not the current distribution. Do not create a duplicate core in another project. Downstream discovery should link to the canonical method and verified package paths. Preserve existing pointers and unrelated work; update a downstream link only after its target and exact package bytes have been checked. A public link does not install a skill, create agents, or grant tool access.

The ADR addition is optional and preserves all seven modes and existing AFC contracts. Consumers without deliberation-receipt/1 support continue standalone and hold only the dependent handoff.
