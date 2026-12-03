# Architecture

```mermaid
flowchart TD
  A[Task + governing source + authorization] --> B[PRISMA preflight and gates]
  B --> C{Composition useful?}
  C -->|No| D[Existing mode or direct answer]
  C -->|Yes| E[Functional commissions using existing modes]
  D --> F[Evidence-aware candidate and receipt]
  E --> F
  F --> G[Human or separately authorized decision]
```

PRISMA owns the method for representation; the domain owns facts, canon, local state and permissions. AOP owns execution routing when intentionally consulted. Moon Source owns its own context-governance methods. Moon Cortex may index PRISMA after verified publication; discovery is not governance or installation. No mandatory external dependency. A host may run a single model or real delegated workers; their existence and independence must be verified, never inferred from profiles.

Adaptive Functional Commissions are a conditional mission-production composition layer. Each commission is a bounded output assignment mapped to an existing PRISMA mode, with its own sources, permitted knowledge, criteria, and stop conditions. Composition can adapt the functional plan to the task; it cannot expand the user's mandate, bypass a mode gate, create an identity registry, or imply separate agents. Keep provenance and evidence status on each contribution through synthesis. Table and Counterproof retain their existing meanings. The temporary profile is a working representation, not an identity registry. The method can change the roster on each task. The reference gate checks mechanical constraints only, while human/editorial review checks source fidelity and output. Persistence is separate from simulation. Public distributions contain generic instructions and synthetic examples only. See [the AFC contract](docs/ADAPTIVE_FUNCTIONAL_COMMISSIONS.md).

ADR is the optional interaction layer above AFC; the [receipt](docs/DELIBERATION_RECEIPT.md) is PRISMA-owned candidate semantics. A separately authorized agentic adapter can consume references and return evidence; no authority or scheduler crosses the boundary.
