# -*- coding: utf-8 -*-
"""
Created on Sat Jun 20 12:33:56 2026

@author: trist
"""

import unittest
from system_functions import calculateOverallGrade

#Unit test for weighted grade calculation
class TestCalculateOverallGrade(unittest.TestCase):

    #testing correct grade calculation
    def test_normal_case_typical_marks(self):
        record = {
            "Student No": "Eduv001",
            "Quiz(10%)": "75",
            "Project(20%)": "50",
            "Final Exam(50%)": "88",
            "Practical(20%)": "65",
        }
        #assertion
        self.assertEqual(calculateOverallGrade(record), 74.5)
    
    #edge case test: missing data
    def test_edge_case_missing_mark(self):
        record = {
            "Student No": "Eduv002",
            "Quiz(10%)": "80",
            "Project(20%)": "", 
            "Final Exam(50%)": "70",
            "Practical(20%)": "90",
        }
        expected = round(61 / 0.80, 1)
        
        #asserton
        self.assertEqual(calculateOverallGrade(record), expected)

    #edge case test: invalid input
    def test_edge_case_invalid_text_mark(self):
        record = {
            "Student No": "Eduv003",
            "Quiz(10%)": "abc",
            "Project(20%)": "60",
            "Final Exam(50%)": "70",
            "Practical(20%)": "80",
        }
        expected = round((60 * 0.20 + 70 * 0.50 + 80 * 0.20) / 0.90, 1)
        #assertion
        self.assertEqual(calculateOverallGrade(record), expected)

    #edge case test: out of range
    def test_edge_case_out_of_range_mark(self):

        record = {
            "Student No": "Eduv004",
            "Quiz(10%)": "150",
            "Project(20%)": "60",
            "Final Exam(50%)": "70",
            "Practical(20%)": "80",
        }
        expected = round((60 * 0.20 + 70 * 0.50 + 80 * 0.20) / 0.90, 1)
        #assertion
        self.assertEqual(calculateOverallGrade(record), expected)



if __name__ == "__main__":
    unittest.main(verbosity=2)