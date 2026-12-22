---
concept: ai-capex-supply-agreements
entity_type: claim
aliases: ["AI supply agreements", "take-or-pay commitments"]
sources: ["../corpus/The AI Boom Is About To Repeat 2000 Gary Marcus, Julien Garran & Jack Gamble.md"]
confidence: medium
created_at: 2026-12-22T09:20:30Z
---

# AI Capex Supply Agreements

## Definition

AI capex supply agreements are large, largely off-balance-sheet contractual commitments in which players in the AI ecosystem promise future purchases of compute, land, power, and hardware. According to Julien Garran of Macro Strategy Partners, these commitments — alongside on-balance-sheet debt and equity purchases — form the hidden funding scaffolding of the AI boom. The most notable figures cited: roughly $310 billion in supply agreements, $120 billion in land and power commitments, and $36.5 billion in take-or-pay contracts, bringing total on- and off-balance-sheet AI funding to approximately $760 billion.

## How it works

Unlike traditional vendor financing (visible on the lender's balance sheet), supply agreements and take-or-pay commitments are typically disclosed only in footnotes or not at all, making the true scale of interdependence between AI companies opaque. A take-or-pay contract obliges the buyer to pay for capacity whether or not it is used, transferring demand risk to the AI firm and revenue certainty to the supplier.

In Garran's framework, these agreements are one of three extra funding channels (with hyperscaler capital and credit markets) that distinguish the current boom from the dot-com era, when Cisco's vendor financing peaked at $3.5 billion after rising 280 percent in 18 months. By comparison, Nvidia's vendor financing grew 2,100 percent over 45 months to $81 billion, and Nvidia also bought $100 billion of shares in its own customers — circular arrangements that inflate reported revenue while masking deteriorating credit quality (e.g., CoreWeave CDS pricing implies a ~55 percent five-year default probability).

The macro significance: with AI contributing about 3 points to GDP (see [[ai-capex-gdp-contribution]]), these commitments represent leveraged, mutually-reinforcing demand among money-losing counterparties. If capex merely stops, Garran estimates 3 points come off US GDP; if commitments unwind, 3–6 points.

## Variants

- **Supply agreements** (~$310B): long-term purchase commitments for chips, compute capacity, and infrastructure components.
- **Land and power commitments** (~$120B): contracted data center sites and energy supply for the buildout.
- **Take-or-pay contracts** (~$36.5B): capacity must be paid for regardless of utilization.
- **Vendor financing**: direct lending by suppliers to customers (see [[nvidia-vendor-financing]]).
- **Equity circularity**: suppliers buying stakes in their own customers (~$100B in Nvidia's case).

## Trade-offs

- **Opacity**: off-balance-sheet structures make total ecosystem leverage hard to assess, understating systemic risk relative to the [[cisco-dotcom-analogy]] benchmark (total AI funding is ~217 times Cisco's 2000 vendor financing).
- **Circularity**: revenue supported by supplier-funded purchases is lower-quality revenue; every ecosystem player except Nvidia loses money (OpenAI lost $2 per $1 of revenue).
- **Rigidity**: take-or-pay terms amplify losses when demand softens, mirroring Cisco's customers double-ordering and then canceling in 2000–2001.
- **Funding fragility**: hyperscalers "blinked" in Q3 as markets punished AI losses; combined with [[ai-funding-channels-closing]] and [[higher-for-longer-rates]] pressuring a weakening [[barbell-economy]] consumer, the credit underpinning these agreements looks increasingly strained.

## See also

- [[ai-bubble-dotcom-analogy]]
- [[ai-capex-gdp-contribution]]
- [[ai-funding-channels-closing]]
- [[barbell-economy]]
- [[cisco-dotcom-analogy]]
- [[cost-of-living-crisis]]
- [[higher-for-longer-rates]]
- [[nvidia-vendor-financing]]