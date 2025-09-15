import java.io.*;
import java.nio.file.*;
import java.util.concurrent.*;

/**
 * WordCountTask is a Fork/Join recursive task that counts the number of words
 * across a set of files. It uses a divide-and-conquer strategy: 
 * - If the number of files is small (<= THRESHOLD), it processes them directly.
 * - Otherwise, it splits the workload into two subtasks.
 */
class WordCountTask extends RecursiveTask<Long> {
    private static final int THRESHOLD = 1; // Minimum workload size to stop dividing
    private final Path[] files;
    private final int start, end;

    /**
     * Constructor for WordCountTask
     * @param files array of file paths
     * @param start starting index (inclusive)
     * @param end ending index (exclusive)
     */
    public WordCountTask(Path[] files, int start, int end) {
        this.files = files;
        this.start = start;
        this.end = end;
    }

    @Override
    protected Long compute() {
        // Base case: if the workload is small enough, process directly
        if ((end - start) <= THRESHOLD) {
            return countWords(files[start]); 
        } else {
            // Recursive case: split workload into two halves
            int mid = (start + end) / 2;
            WordCountTask left = new WordCountTask(files, start, mid);
            WordCountTask right = new WordCountTask(files, mid, end);

            left.fork(); // Execute left subtask asynchronously
            long rightResult = right.compute(); // Compute right subtask synchronously
            long leftResult = left.join(); // Wait for left subtask to finish

            return leftResult + rightResult;
        }
    }

    /**
     * Count words in a single file
     * @param file path of the file
     * @return number of words in the file
     */
    private long countWords(Path file) {
        try {
            String content = Files.readString(file);
            return content.split("\\s+").length;
        } catch (IOException e) {
            e.printStackTrace();
            return 0;
        }
    }
}

/**
 * Main class for running parallel and sequential word counting.
 * It compares performance using ForkJoinPool vs sequential processing
 * and calculates speedup and estimated span.
 */
public class Main {
    public static void main(String[] args) throws IOException {
        Path dir = Paths.get("src/data"); // folder containing files
        Path[] files = Files.list(dir).toArray(Path[]::new);

        long start, end;

        // ---- Parallel processing with ForkJoin ----
        try (ForkJoinPool pool = new ForkJoinPool()) {
            start = System.currentTimeMillis();
            long totalWords = pool.invoke(new WordCountTask(files, 0, files.length));
            end = System.currentTimeMillis();

            System.out.println("Parallel total words: " + totalWords);
            System.out.println("Parallel time: " + (end - start) + " ms");
        }

        // ---- Sequential processing ----
        long startSeq = System.currentTimeMillis();
        long totalSeq = countWordsSequential(files);
        long endSeq = System.currentTimeMillis();
        System.out.println("Sequential total words: " + totalSeq 
                + " in " + (endSeq - startSeq) + " ms");

        // ---- Speedup calculation ----
        double speedup = (double)(endSeq - startSeq) / (end - start);
        System.out.println("Speedup: " + speedup + "x");

        // ---- Estimate Span ----
        long span = estimateSpan(files);
        System.out.println("Estimated Span: " + span + " ms");
    }

    /**
     * Count words sequentially in all files
     * @param files array of file paths
     * @return total word count
     */
    private static long countWordsSequential(Path[] files) {
        long total = 0;
        for (Path file : files) {
            try {
                String content = Files.readString(file);
                total += content.split("\\s+").length;
            } catch (IOException e) {
                e.printStackTrace();
            }
        }
        return total;
    }

    /**
     * Estimate the span (critical path time).
     * It measures the maximum time taken to process a single file.
     * @param files array of file paths
     * @return estimated span time (ms)
     */
    private static long estimateSpan(Path[] files) {
        long maxTime = 0;
        for (Path file : files) {
            try {
                long start = System.currentTimeMillis();
                String content = Files.readString(file);
                content.split("\\s+"); // just simulate processing
                long end = System.currentTimeMillis();
                long duration = end - start;
                if (duration > maxTime) {
                    maxTime = duration;
                }
            } catch (IOException e) {
                e.printStackTrace();
            }
        }
        return maxTime + 1; // add 1 ms to avoid zero span
    }
}
