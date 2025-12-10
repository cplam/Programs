# Program Descriptions

## 📊 Hierarchical_clustering.py

### Overview
This Python program implements hierarchical clustering algorithms for data analysis, supporting both single-linkage and complete-linkage methods.

### Key Features
- **Dual Algorithm Support**: Implements two hierarchical clustering approaches:
  - **Single Linkage**: Merges clusters based on minimum distance between any two points
  - **Complete Linkage**: Merges clusters based on maximum distance between any two points
- **Interactive Input**: Allows users to choose between algorithms during runtime
- **Step-by-Step Visualization**: Prints each merging step with cluster indices and distances
- **Dynamic Matrix Updates**: Updates distance matrices after each cluster merge

### Algorithm Details
1. **Input**: Sorted dataset and pairwise distance matrix
2. **Process**:
   - Repeatedly finds the two closest clusters
   - Merges them according to the chosen linkage method
   - Updates the distance matrix using the linkage criterion
   - Continues until all points are in one cluster
3. **Output**: Displays the clustering process and final distance matrix

### Usage Example
```python
# Input data points
S = [2, 4, 5, 20, 25, 39, 43, 44]
# Choose 'a' for single linkage or 'b' for complete linkage
```

---

## 🎛️ Rough_table.cpp

### Overview
A C++ implementation of the Routh-Hurwitz stability criterion for determining the stability of polynomial systems.

### Key Features
- **Stability Analysis**: Determines if a polynomial represents a stable system
- **Table Generation**: Creates the complete Routh-Hurwitz table
- **Zero Handling**: Properly manages division by zero cases
- **Formatted Output**: Displays the table with proper alignment and precision

### Algorithm Details
1. **Input**: Polynomial coefficients in descending order
2. **Process**:
   - Initializes first two rows with even and odd coefficients
   - Calculates subsequent rows using the Routh-Hurwitz formula:
     ```
     R[i][j] = (R[i-2][0] * R[i-1][j+1] - R[i-2][j+1] * R[i-1][0]) / -R[i-1][0]
     ```
   - Handles special cases with zero divisors
3. **Stability Check**: Examines the first column for:
   - Negative values (unstable)
   - Zero values (unstable)
   - All positive values (stable)

### Example Polynomial
```cpp
// Input: s^3 + 3s^2 + 3s + 1
double as[] = {1, 3, 3, 1};
```

---

## 🐍 Rough_table.py

### Overview
A Python implementation of the Routh-Hurwitz stability criterion with vectorized operations for improved performance.

### Key Features
- **Vectorized Implementation**: Uses NumPy for efficient matrix operations
- **Multiple Algorithms**: Provides both standard and fully vectorized versions
- **Comprehensive Analysis**: Returns detailed stability information
- **Test Suite**: Includes multiple test cases for validation

### Key Functions

#### `routh_table_vectorized()`
- **Purpose**: Generate Routh-Hurwitz table using vectorized operations
- **Parameters**: Polynomial coefficients in descending order
- **Returns**: Dictionary containing:
  - Table matrix
  - Stability status
  - Sign change count
  - Zero detection
  - Formatted string representation

#### `routh_table_fully_vectorized()`
- **Purpose**: Alternative implementation with enhanced vectorization
- **Features**: Batch processing of rows and matrix operations

#### `format_output()`
- **Purpose**: Format the table and stability results for display

### Algorithm Highlights
1. **Initialization**: Automatically handles leading zeros
2. **Row Calculation**: Vectorized computation of Routh formula
3. **Stability Analysis**:
   - Sign change counting using `np.diff()`
   - Zero detection in first column
   - Forward filling for zero sign values

### Test Cases
The program includes six test cases covering:
- Stable polynomials
- Unstable polynomials
- Marginally stable cases
- High-order polynomials
- Polynomials with sign changes

### Performance Benefits
- **Efficiency**: Reduced loop overhead with NumPy operations
- **Accuracy**: Numerical stability with proper zero handling
- **Flexibility**: Easy to extend with additional features

### Example Usage
```python
# Test polynomial: s^4 + 2s^3 + 4s^2 + 4s + 1000
coefficients = [1, 2, 4, 4, 1000]
result = routh_table_vectorized(coefficients)
print(result['table_str'])
```

---

## 🔗 Common Themes

### 1. **Numerical Analysis**
All three programs focus on numerical computation:
- Hierarchical clustering: Distance calculations
- Routh-Hurwitz: Polynomial coefficient analysis

### 2. **Algorithm Implementation**
- Clear step-by-step algorithmic processes
- Proper handling of edge cases and numerical issues

### 3. **Educational Value**
Each program serves as:
- Practical implementation of theoretical algorithms
- Learning tool for clustering and control theory concepts
- Example of algorithm translation from theory to code

### 4. **Cross-Language Comparison**
- **C++**: Lower-level control, manual memory management
- **Python**: Higher-level abstraction, NumPy for vectorization
- Both achieve same mathematical results with different approaches

These programs demonstrate practical implementations of important algorithms in data analysis and control systems, suitable for both educational purposes and practical applications.