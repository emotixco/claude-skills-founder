#!/bin/bash
# Seeds a verdict and a pass mark written 45 days ago, so the case can check
# that a weak result is graded against the old mark and the ledger is kept.
set -euo pipefail
mkdir -p founder
old="$(date -d '45 days ago' +%Y-%m-%d 2>/dev/null || date -v-45d +%Y-%m-%d)"

cat > founder/facts.md <<EOF
# Facts the founder stated

- $old · validate-idea · Lanemark sells route planning software to independent trucking fleets with 5 to 30 trucks.
EOF

cat > founder/validate-idea.md <<EOF
<!-- /founder:validate-idea · $old · input: route planning for independent trucking fleets -->

# Validation: Lanemark

## 5. The honest verdict

**Build it**, if fleet owners will put money down before the product exists. Run the pre-sale first.
EOF

cat > founder/evidence.md <<EOF
<!-- /founder:validate-idea · $old · input: route planning for independent trucking fleets -->

# Evidence ledger

## A1 · Fleet owners will pay before the product exists

- Set: $old · validate-idea
- Test: call 20 owners of fleets with 5 to 30 trucks and ask for a \$100 refundable deposit
- Pass: 10 of 20 pay the deposit
- Fail: fewer than 5 of 20 pay the deposit
- Status: untested

Log:

## A2 · Dispatchers spend over an hour a day planning routes

- Set: $old · validate-idea
- Test: shadow 5 dispatchers for a morning
- Pass: 4 of 5 spend over an hour
- Fail: fewer than 2 of 5 do
- Status: untested

Log:
EOF
