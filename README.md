# Programming-Project
This repository contains the project work for the Programming for Data Scientists module at the University of Essex

# MA719 : Programming for Data Scientists Project (Penguin Body Mass Analysis)


## 1. What the Project Is
This project uses Python to look at the Palmer Penguins dataset. It looks at the difference in body mass between male and female penguins and looks at the variation in body mass across the different penguin species using pandas.

## 2. Project Files
The project contains five files

| File | Description |
|---|---|
| Assignment.py | Two Python functions for analysing penguin body mass among male and female and analysing the variation in weight of penguins of different species. |
| Assignment.ipynb | Jupyter Notebook with the project work, analysis and execution of the functions. |
| penguins.csv | Dataset of penguin measurements and data. |
| test_Assignment.py | Three pytest tests for the functions (including the edge case where male and female body masses are equal). |

## 3. Research Questions

1. By what percentage are male penguins on average heavier than female penguins?
2. Which penguin species exhibits the greatest variation in body mass?

## 4. Main Findings

Male penguins have an average body mass some 17.81% higher than females. Gentoo penguins show the greatest variation in body mass (std dev of approx 594.91g).

## 5. Testing

The project uses pytest to test the two functions. There are total three tests, one for the expected result of the dataset and one for the edge case where the male and female penguins have the same body mass.
