import unittest
import sys
sys.path.insert(0,'../src')
from app import greet

class TestApp(unittest.TestCase):
def test_greet_default(self):
self.assertEqual(greet(), "Hello, World! Welcome to DevOps Project 1.")

if name == 'main':
unittest.main()
