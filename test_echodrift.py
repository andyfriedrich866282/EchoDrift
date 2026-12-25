# test_echodrift.py
"""
Tests for EchoDrift module.
"""

import unittest
from echodrift import EchoDrift

class TestEchoDrift(unittest.TestCase):
    """Test cases for EchoDrift class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = EchoDrift()
        self.assertIsInstance(instance, EchoDrift)
        
    def test_run_method(self):
        """Test the run method."""
        instance = EchoDrift()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
