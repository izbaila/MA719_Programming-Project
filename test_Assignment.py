

import pytest
import pandas as pd

from Assignment import compare_body_mass, species_variable_weight

# Check body mass difference in terms of percentage using the penguins dataset
def test_compare_body_mass():
  df = pd.read_csv("penguins.csv")
  assert compare_body_mass(df) == 17.81

# Check maximum standard deviation using the penguins dataset
def test_species_variable_weight():
  df = pd.read_csv("penguins.csv")
  assert species_variable_weight(df) == 594.91

# Edge case: equal weights give a 0% difference
def test_compare_body_mass_equal_weights():
  df = pd.DataFrame({"sex": ["male", "female"], "body_mass_g": [4000, 4000]})
  assert compare_body_mass(df) == 0.0