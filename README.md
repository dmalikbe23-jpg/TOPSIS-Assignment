# Title: TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)

This project implements the **TOPSIS multi-criteria decision-making technique** to rank alternatives based on multiple conflicting criteria.  
The assignment is implemented as a **command-line tool**, a **Python package**, and a **web service**.

---

## 1. Methodology

The TOPSIS method ranks alternatives based on their distance from an **ideal best** and an **ideal worst** solution.

### Workflow
```text
Input CSV
   ↓
Validation of Inputs
   ↓
Normalization of Decision Matrix
   ↓
Weighted Normalization
   ↓
Ideal Best & Ideal Worst
   ↓
Distance Calculation
   ↓
TOPSIS Score Computation
   ↓
Ranking of Alternatives
```

### Explanation of Steps

- **Input Validation**: Checks file existence, numeric values, correct weights & impacts.
- **Normalization**: Removes scale differences among criteria.
- **Weight Application**: Assigns importance to each criterion.
- **Ideal Solutions**:
  - Positive impact (+): higher value preferred
  - Negative impact (-): lower value preferred
- **Distance Calculation**: Euclidean distance from ideal best and worst.
- **Scoring & Ranking**: Higher TOPSIS score → better rank.

---

## 2. Description

- Input Type: CSV File
- Decision Criteria: Multiple numerical columns
- Weights: User-defined (comma separated)
- Impacts: `+` or `-` for each criterion
- Output: Ranked alternatives based on TOPSIS score

---

## 3. Input / Output Format

### Input File Format

| Fund Name | P1  | P2  | P3  | P4  | P5  |
|----------|-----|-----|-----|-----|-----|
| M1 | 0.67 | 0.45 | 6.5 | 42.6 | 12.56 |
| M2 | 0.60 | 0.36 | 3.6 | 53.3 | 14.47 |
| M3 | 0.82 | 0.67 | 3.8 | 63.1 | 17.10 |

---

### Output File Format

| Fund Name | P1 | P2 | P3 | P4 | P5 | TOPSIS Score | Rank |
|----------|----|----|----|----|----|--------------|------|
| M5 | 0.76 | 0.58 | 4.8 | 43.0 | 12.29 | 80.51 | 1 |
| M1 | 0.67 | 0.45 | 6.5 | 42.6 | 12.56 | 50.28 | 2 |
| M3 | 0.82 | 0.67 | 3.8 | 63.1 | 17.10 | 30.07 | 3 |

---

## 4. Result Analysis

- Alternatives with **higher TOPSIS score** are ranked better.
- The method balances both **benefit** and **cost** criteria.
- Ranking helps decision-makers choose the most suitable option.

---

## 5. Screenshot of Web Interface
<img width="739" height="619" alt="image" src="https://github.com/user-attachments/assets/a427d8ea-ebb6-4c18-8c90-15bf27a732e1" />
