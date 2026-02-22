"""Tests for Dead code detection report."""
import pytest, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from deadCodeDetector import DeadCodeDetector
from usageAnalyzer import UsageAnalyzer

class TestMain:
    def test_basic(self):
        obj = DeadCodeDetector()
        assert obj.process({"key": "val"}) is not None
    def test_empty(self):
        obj = DeadCodeDetector()
        assert obj.process(None) is None
    def test_stats(self):
        obj = DeadCodeDetector()
        obj.process({"x": 1})
        assert obj.get_stats()["processed"] == 1

class TestSupport:
    def test_basic(self):
        obj = UsageAnalyzer()
        assert obj.process({"key": "val"}) is not None

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
