import pandas as pd
import matplotlib.pyplot as plt

def compare_body_mass(data):
  """Check male penguin weights more of female """

  #compute average body mass of male and female penguins individually
  gender_mass = data.groupby("sex")["body_mass_g"].mean()

  weight_diff = (gender_mass.max() - gender_mass.min() )
  weight_diff_percent = (weight_diff/gender_mass.min()*100)
  print(f"Male penguins weigh {weight_diff:.1f} grams more than female penguins ({gender_mass.max():.1f} vs. {gender_mass.min():.1f}) g, which is approximately {weight_diff_percent:.2f}% heavier.")

  #show through bar plot
  plt.bar(["Male", "Female"],[gender_mass["male"],gender_mass["female"]])
  plt.xlabel("Gender")
  plt.ylabel("Average weight")
  plt.title("Male vs Female Average Weight")
  return round(weight_diff_percent,2)


def species_variable_weight(data):

  """Identify the species with the greatest variation in body mass."""

  sp = data.groupby("species")["body_mass_g"].std()
  max_island = sp.max()
  print(f"{sp}\n------------\n{sp.idxmax()} shows max variation. Its standard deviation value is {sp.max():.1f} ")

  #show through bar plot
  plt.bar(sp.index, sp.values)
  plt.xlabel("Species")
  plt.ylabel("Body Mass Std Dev (g)")
  plt.title("Body Mass Variability by Species")
  return round(max_island,2)
