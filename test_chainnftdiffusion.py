# test_chainnftdiffusion.py
"""
Tests for ChainNFTDiffusion module.
"""

import unittest
from chainnftdiffusion import ChainNFTDiffusion

class TestChainNFTDiffusion(unittest.TestCase):
    """Test cases for ChainNFTDiffusion class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainNFTDiffusion()
        self.assertIsInstance(instance, ChainNFTDiffusion)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainNFTDiffusion()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
