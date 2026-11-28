# Migration and compatibility

PRISMA's canonical source is the [public repository](https://github.com/luahelenammc/PRISMA), with [PRISMA.md](../PRISMA.md) as the method authority. Version `0.2.0-rc.1` is a proposed source candidate pending merge to `main`; it is not yet the current public `main` content and has no separate tag. Until the merge is completed and read back, use the existing public branch and package artifacts as authoritative. The `v0.1.0-rc.1` tag remains a historical release.

## Compatibility

When merged, version 0.2.0-rc.1 will add optional Adaptive Functional Commissions around bounded missions. It preserves the existing seven modes and the `reference.gate` API. Consumers that do not use commissions can continue with the existing direct or mode-based workflow; no migration is required. The commission reference gate is additive and checks caller-supplied state only. It does not verify real consent, tools, execution, or remote readback.

## Distribution and downstream links

While this candidate is pending merge, use the current public repository files and checked-in deterministic ZIPs as the source for released content; candidate ZIPs become current only after the merge and package readback. Do not create a duplicate core in another project or treat the historical 0.1.0-rc.1 archive as current after the successor is verified. Downstream discovery should link to the canonical method and verified package paths. Preserve existing pointers and unrelated work; update a downstream link only after its target and exact package bytes have been checked. A public link does not install a skill, create agents, or grant tool access.
