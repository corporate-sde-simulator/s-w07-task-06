# FINSERV-4244: Refactor dead code detector

**Status:** In Progress · **Priority:** Medium
**Sprint:** Sprint 29 · **Story Points:** 5
**Reporter:** Meera Sharma (Tech Lead) · **Assignee:** You (Intern)
**Due:** End of sprint (Friday)
**Labels:** `backend`, `python`, `tooling`, `code-quality`
**Task Type:** Code Maintenance

---

## Description

The dead code detector scans function call graphs to find unreachable code. It works but has quality issues. Refactor without changing behavior.

## Acceptance Criteria

- [ ] Hardcoded ignore list moved to configurable parameter
- [ ] Debug print statements removed (5 found)
- [ ] Redundant graph traversal in detect() consolidated
- [ ] All tests still pass
