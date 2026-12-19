<!-- 1. What is NumPy and why is it faster than Python lists for numerical operations?
Numpy is the python library which is used for numerical computation, creating multidimensional array, mathematical operations, linear algebra and vectorization. It is faster than python lists because it is stored in contigious memory and implemented in optimized C with vectorization support.

2. What is the difference between a Python list and a NumPy array?
Python list can contain different data types,stores references to Python objects, limited numerical operation, more object overhead  and numpy array has homogenous data types, stores numerical data in a compact buffer, supports vectorized operations, generally more memory-efficient for numerical data.

3. What is an ndarray?
An ndarray is NumPy's fundamental N-dimensional array object. It stores elements of a specified data type and provides attributes such as shape, dimensions and size.


4. What is the difference between reshape() and flatten()?
Reshape changes the shape while preserving the number of elements while flatten() is used for converting 2D into 1D and returns a copy.

5. What is broadcasting in NumPy?
Broadcasting is NumPy's mechanism for performing operations on arrays of different shapes without explicitly replicating their data, provided their dimensions are compatible.

6. What is vectorization?
Vectorization means performing operations on entire arrays rather than explicitly iterating through individual elements using Python loops


7. What is the difference between a Pandas Series and DataFrame?
Pandas series is one dimensional data structure, it has an index, contains one column, can contain one data type while dataframe is two dimesional data structure, has row and column labels, contains multiple columns, different columns can have different types.


8. What is the difference between loc and iloc?
loc is for label based retrieval on the other had iloc is about index position based retrieval

9. What is the difference between axis=0 and axis=1?
- axis=0: Operation happens down the rows, producing a result for each column.
- axis=1: Operation happens across the columns, producing a result for each row.

10. What is the difference between describe() and info()?
info() gives Structure, column names, data types and non-null counts while describe() gives statistical summary such as count, mean, standard deviation, minimum, quartiles and maximum.

Why would you prefer NumPy vectorization over Python loops when processing millions of numerical observations? Explain both performance and memory considerations. 

Performance
- NumPy reduces Python interpreter overhead.
- Operations execute in compiled code.
- Contiguous numerical data often improves cache efficiency.
- Vectorization can leverage optimized CPU instructions.
Memory
- NumPy arrays generally have less per-element overhead than Python lists.
- However, vectorized expressions can create temporary arrays.
- Large intermediate arrays can increase peak memory consumption.
- In-place operations and chunking can help manage memory.





-->