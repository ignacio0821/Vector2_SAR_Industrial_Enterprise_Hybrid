# Companion Computer Field Deployment & Idempotency Checklist

## Pre-Deployment Verification
1. Verify Python 3.13 virtual environment and pinned equirements.txt dependencies.
2. Execute pytest -v offline verification suite (	est_industrial_enterprise_hybrid.py).
3. Run pre-commit run --all-files to verify zero secret leakage and clean syntax.
4. Confirm mailbox_triggered initializes to False prior to launch.
