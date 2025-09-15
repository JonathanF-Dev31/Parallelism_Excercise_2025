# Parallelism Exercise – Word Count in Python & Java

## Introduction

This project demonstrates **parallel and sequential processing** by implementing a **word count** program in both **Python** and **Java**.  

The main goals are:
- Compare sequential execution (`T₁`) against parallel execution (`T_P`).
- Estimate the **span** (`T∞`, time of the largest task).
- Calculate **Speedup** and **Parallelism**.
- Analyze the impact of **workload balance** and the usefulness of adding more processors.

This exercise uses:
- **Python** with `multiprocessing.Pool`
- **Java** with `ForkJoinPool` and the Fork/Join framework

---

## How to Clone the Repository

```bash
git clone https://github.com/usuario/Parallelism_Exercise.git
cd Parallelism_Exercise
```

## How to Run the Programs

## Python 
1. Navigate to the project folder:

```bash
cd src
```

2. Run the Python script:
```bash
python3 app.py
```

3. To generate large files for testingß
```bash
python3 create_files.py
```

## Java
1. Navigate to the project folder:
```bash
cd src
```

2. Compile the Java program:
```bash
javac Main.java
```

3. Run the program:
```bash
java Main
```

---

## Python Results

### Experiment

Executed with 3 files of different sizes:

- File 1: ~8.2M words

- File 2: ~82M words

- File 3: ~168M words

### Output
```bash
Time to count 8220601 words: 0.15 sec
Time to count 82205461 words: 1.55 sec
Time to count 168356791 words: 3.24 sec
Time to sum words in sequential process: 0.000002 sec
Sequential: 258782853 words in 4.95 sec

Time to count 8220601 words: 0.17 sec
Time to count 82205461 words: 1.55 sec
Time to count 168356791 words: 3.42 sec
Parallel: 258782853 words in 3.50 sec

Speedup: 1.41x
Span of this process: 3.24 sec
Parallelism of this process is approximately: 2
```
### Analysis

- Sequential time (T₁): 4.95 s

- Parallel time (T_P): 3.50 s

- Span (T∞): 3.24 s

- Speedup: 1.41x

- Parallelism (T₁ / T∞): ~2

Adding more processors has limited benefit because the largest file dominates execution time. If one file is much larger than the others, we get workload imbalance.

---

## Java Results

### Experiment

Same dataset (~258M words total).

### Output
```bash
Parallel total words: 258782853
Parallel time: 7779 ms
Sequential total words: 258782853 in 9555 ms
Speedup: 1.23x
Estimated Span: 5193 ms
```
### Analysis

- Sequential time (T₁): 9555 ms

- Parallel time (T_P): 7779 ms

- Span (T∞): 5193 ms

- Speedup: 1.23x

Similar to Python: limited improvement due to imbalance. The Fork/Join framework helps, but the critical path (largest file) sets a hard limit on performance.

---

## Graph

!['Graph'](src/images/Parallelism_Excercise.png)

## Conclusions

1. Speedup is modest (1.2x–1.4x) because the workload is unbalanced.

2. The span shows that the largest file dominates execution time.

4. Adding more processors does not always yield linear speedup, especially with skewed input sizes.

5. Workload balance is crucial — splitting files into smaller chunks could improve parallel efficiency.

6. Both Python (multiprocessing) and Java (ForkJoinPool) confirm these concepts consistently.