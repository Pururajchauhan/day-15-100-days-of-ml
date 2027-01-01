"""
Day 15: NumPy Random Numbers and Seeds
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

import numpy as np

rng = np.random.default_rng(15)  # seed = day number, fully reproducible
scores = rng.integers(35, 100, size=(6, 4))  # 6 students, 4 subjects

print("Topic: NumPy Random Numbers and Seeds")
print("Scores:\n", scores)
print("Shape:", scores.shape, "| dtype:", scores.dtype)
print("Per-student average:", scores.mean(axis=1).round(1))
print("Per-subject average:", scores.mean(axis=0).round(1))
print("Students averaging 60+:", int((scores.mean(axis=1) >= 60).sum()))
print("Scaled scores (x1.1, capped at 100):\n", np.minimum(scores * 1.1, 100).round(1))
