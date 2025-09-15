import os
import time
from multiprocessing import Pool


def count_words(file_path):
    """
    Count the number of words in a file and measure the time taken.

    Args:
        file_path (str): Path to the text file.

    Returns:
        tuple: (word_count, elapsed_time)
            - word_count (int): Number of words in the file.
            - elapsed_time (float): Time taken to read and count words.
    """
    start = time.time()
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    words = len(text.split())
    end = time.time()
    elapsed_time = end - start
    print(f"Time to count {words} words: {elapsed_time:.2f} sec")
    return words, elapsed_time


if __name__ == "__main__":
    # Directory containing text files
    folder = "src/data"
    files = [os.path.join(folder, f) for f in os.listdir(folder)]

    # --------------------------
    # Sequential Processing
    # --------------------------
    start = time.time()

    total_words_file_1, time_file_1 = count_words(files[0])
    total_words_file_2, time_file_2 = count_words(files[1])
    total_words_file_3, time_file_3 = count_words(files[2])

    end = time.time()
    time_counting_sequential = end - start

    # Sum words (reduction step separated)
    start = time.time()
    total_words_sequential = sum([total_words_file_1,
                                  total_words_file_2,
                                  total_words_file_3])
    end = time.time()
    time_sum_sequential = end - start
    print(f"Time to sum words in sequential process: {time_sum_sequential:.6f} sec")

    total_time_sequential = time_counting_sequential + time_sum_sequential
    print(f"Sequential: {total_words_sequential} words in {total_time_sequential:.2f} sec")

    # --------------------------
    # Parallel Processing
    # --------------------------
    start = time.time()
    with Pool() as pool:
        results = pool.map(count_words, files)

    # results -> list of tuples (words, time_per_file)
    total_words_per_file, time_per_file = zip(*results)
    total_words_parallel = sum(total_words_per_file)

    end = time.time()
    total_time_parallel = end - start

    print(f"Parallel: {total_words_parallel} words in {total_time_parallel:.2f} sec")

    # --------------------------
    # Performance Metrics
    # --------------------------
    # Speedup = T1 / Tp
    speedup = total_time_sequential / total_time_parallel
    print(f"Speedup: {speedup:.2f}x")

    # Span = max execution time of a file + reduction time
    span = max([time_file_1, time_file_2, time_file_3]) + time_sum_sequential
    print(f"Span of this process: {span:.2f} sec")

    # Parallelism = T1 / Span
    parallelism = round(total_time_sequential / span)
    print(f"Parallelism of this process is approximately: {parallelism}")