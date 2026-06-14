# Practice: Frequencies in a Limited Array

### Problem
Given array of size n with elements from 1 to n, count frequency of each number 1 to n.

### Approach: O(1) Extra Space
Uses array elements as indices. Modulo and division trick to store counts in-place.

Time: O(n) | Space: O(1)

### Run
```bash
python colab.py          # CLI
streamlit run app.py     # Web UI