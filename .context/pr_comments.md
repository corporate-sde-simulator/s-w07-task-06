# PR Review - Dead code detection report (by Sneha Jain)

## Reviewer: Neha Sharma
---

**Overall:** Good foundation but critical bugs need fixing before merge.

### `deadCodeDetector.py`

> **Bug #1:** Function call detection misses indirect calls through variable references and marks used code as dead
> This is the higher priority fix. Check the logic carefully and compare against the design doc.

### `usageAnalyzer.py`

> **Bug #2:** Import analysis only checks top-level imports and misses conditional and lazy imports
> This is more subtle but will cause issues in production. Make sure to add a test case for this.

---

**Sneha Jain**
> Acknowledged. I have documented the issues for whoever picks this up.
