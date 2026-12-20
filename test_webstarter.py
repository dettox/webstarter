# test_webstarter.py
"""
Tests for webstarter module.
"""

import unittest
from webstarter import webstarter

class Testwebstarter(unittest.TestCase):
    """Test cases for webstarter class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = webstarter()
        self.assertIsInstance(instance, webstarter)
        
    def test_run_method(self):
        """Test the run method."""
        instance = webstarter()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
