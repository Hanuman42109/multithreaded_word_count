import threading
from collections import Counter
import sys

def process_segment(segment_id, text_segment, results):
    """
    Function executed by each thread.
    Counts word frequencies in its text segment.
    """
    words = text_segment.lower().split()
    counter = Counter(words)

    results[segment_id] = counter

    print(f"\nThread {segment_id} intermediate word count:")
    for word, count in counter.items():
        print(f"{word}: {count}")


def main():
    if len(sys.argv) != 3:
        print("Usage: python multithreaded_word_count.py <filename> <num_segments>")
        sys.exit(1)

    filename = sys.argv[1]
    num_segments = int(sys.argv[2])

    # Read file
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    words = text.split()
    total_words = len(words)
    segment_size = total_words // num_segments

    threads = []
    results = {}

    # Create segments and threads
    for i in range(num_segments):
        start = i * segment_size
        end = None if i == num_segments - 1 else (i + 1) * segment_size
        segment_words = words[start:end]
        segment_text = " ".join(segment_words)

        thread = threading.Thread(
            target=process_segment,
            args=(i, segment_text, results)
        )
        threads.append(thread)
        thread.start()

    # Wait for all threads to finish
    for thread in threads:
        thread.join()

    # Consolidate results
    final_counter = Counter()
    for counter in results.values():
        final_counter.update(counter)

    print("\nFinal consolidated word frequency:")
    for word, count in final_counter.items():
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()