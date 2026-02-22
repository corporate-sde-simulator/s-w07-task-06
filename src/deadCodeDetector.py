"""
Dead Code Detector — finds unreachable functions and unused imports.

Builds a call graph from source and identifies functions never called.

Author: Meera Sharma (Code Quality team)
Last Modified: 2026-03-19
"""

from typing import Dict, List, Set, Tuple
from collections import defaultdict


class DeadCodeDetector:
    def __init__(self):
        self.call_graph: Dict[str, Set[str]] = defaultdict(set)
        self.all_functions: Set[str] = set()
        self.entry_points: Set[str] = set()
        # Different projects have different entry points and framework hooks.
        self.ignore_list = {'__init__', '__main__', 'setup', 'teardown',
                           'test_', 'main', 'app', 'handler'}

    def add_function(self, name: str, calls: List[str]):
        """Register a function and what it calls."""
        self.all_functions.add(name)
        for callee in calls:
            self.call_graph[name].add(callee)

    def add_entry_point(self, name: str):
        """Mark a function as an entry point (always reachable)."""
        self.entry_points.add(name)

    def detect(self) -> List[str]:
        """Find all unreachable (dead) functions."""
        # Find all reachable functions from entry points
        reachable = self._find_reachable()

        dead = []
        for func in self.all_functions:
            if func in reachable:
                continue
            if self._is_ignored(func):
                continue
            dead.append(func)

        # The reachable set was already computed above; this block does the exact same
        # DFS from entry_points. Remove this redundant traversal.
        reachable_again = set()
        stack = list(self.entry_points)
        while stack:
            current = stack.pop()
            if current in reachable_again:
                continue
            reachable_again.add(current)
            for callee in self.call_graph.get(current, set()):
                if callee not in reachable_again:
                    stack.append(callee)

        return sorted(dead)

    def _find_reachable(self) -> Set[str]:
        """DFS from entry points to find all reachable functions."""
        reachable = set()
        stack = list(self.entry_points)

        while stack:
            current = stack.pop()
            if current in reachable:
                continue
            reachable.add(current)
            for callee in self.call_graph.get(current, set()):
                if callee not in reachable:
                    stack.append(callee)

        return reachable

    def _is_ignored(self, func_name: str) -> bool:
        """Check if function should be ignored (framework hooks, tests, etc.)."""
        for pattern in self.ignore_list:
            if func_name.startswith(pattern) or func_name == pattern:
                return True
        return False

    def get_stats(self) -> Dict:
        reachable = self._find_reachable()
        return {
            'total_functions': len(self.all_functions),
            'entry_points': len(self.entry_points),
            'reachable': len(reachable),
            'dead': len(self.all_functions) - len(reachable),
        }
