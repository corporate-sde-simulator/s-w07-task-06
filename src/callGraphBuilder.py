"""
Call Graph Builder — constructs function call graphs from source code.

Author: Meera Sharma (Code Quality team)
Last Modified: 2026-03-19
"""

import re
from typing import Dict, List, Set


class CallGraphBuilder:
    """Builds call graphs from source code by parsing function definitions and calls."""

    def __init__(self):
        self.functions: Dict[str, Dict] = {}

    def parse_python(self, source: str) -> Dict[str, List[str]]:
        """Parse Python source to extract functions and their calls."""
        func_pattern = re.compile(r'^def\s+(\w+)\s*\(', re.MULTILINE)
        call_pattern = re.compile(r'(\w+)\s*\(')

        # Find all function definitions
        defined = set()
        for match in func_pattern.finditer(source):
            defined.add(match.group(1))

        # For each function, find what it calls
        result = {}
        lines = source.split('\n')
        current_func = None
        indent_level = 0

        for line in lines:
            func_match = re.match(r'^def\s+(\w+)\s*\(', line)
            if func_match:
                current_func = func_match.group(1)
                result[current_func] = []
                continue

            if current_func and line.strip():
                calls = call_pattern.findall(line)
                for call in calls:
                    if call in defined and call != current_func:
                        result[current_func].append(call)

        return result

    def build_graph(self, source: str, detector) -> None:
        """Parse source and add to detector."""
        parsed = self.parse_python(source)
        for func, calls in parsed.items():
            detector.add_function(func, calls)
