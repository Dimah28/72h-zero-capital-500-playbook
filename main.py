"""The 72-Hour Zero-Capital $500 Playbook.

Writes one tight, step-by-step playbook to /output/entry.txt.
Every step names the platform, the buyer and their pain, the
deliverable, the price, and the exact outreach message to send.
$0 upfront; every dollar is paid on completion; the sums add up:
$150 + $150 + $200 = $500 inside 72 hours.
Standard library only; deterministic.
"""

import os

PLAYBOOK = """ZERO-CAPITAL $500 IN 72 HOURS — $0 UPFRONT
H0-6 UPWORK: Buyer: Shopify stores with a broken checkout (search "Shopify checkout bug"). Pain: lost sales. Job: fix checkout in 24h with AI. Price: $150 on completion (Upwork escrow). Send 10 proposals: "Hi [Name], your checkout fails at [step] — I fix it in 24h for $150, pay only when orders flow. Reply YES."
H6-30 DELIVER job 1 ($150 in). Send 10 more proposals while building.
H30-48 CONTRA: Buyer: Etsy sellers with slow shops. Pain: shoppers bounce before buying. Job: 1-day speed + SEO fix. Price: $150 on completion. Message: "Hi [Name], your shop loads in [X]s — I cut it under 2s in a day for $150, pay only if faster. Reply YES."
H48-72 FIVERR: Buyer: course creators, no sales page. Pain: traffic, no sales. Job: landing page in 24h. Price: $200 on completion. Message: "Hi [Name], I build your sales page in 24h for $200, pay only when live. Reply YES."
TOTAL: $150 + $150 + $200 = $500 in 72 hours. No blog, no audience, $0 upfront."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
