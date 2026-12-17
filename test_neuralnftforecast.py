# test_neuralnftforecast.py
"""
Tests for NeuralNFTForecast module.
"""

import unittest
from neuralnftforecast import NeuralNFTForecast

class TestNeuralNFTForecast(unittest.TestCase):
    """Test cases for NeuralNFTForecast class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralNFTForecast()
        self.assertIsInstance(instance, NeuralNFTForecast)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralNFTForecast()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
