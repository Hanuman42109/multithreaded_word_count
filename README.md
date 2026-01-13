# Multithreaded Word Frequency Counter

## Overview
This project demonstrates the use of multithreading to process a text file concurrently and compute word frequencies. The program divides a text file into multiple segments, processes each segment using a separate thread, and consolidates the results into a final word-frequency count. The objective is to understand how operating systems manage concurrency through threads.

## Features
- Accepts a text file as input
- Accepts the number of segments (threads) as a command-line argument
- Uses multithreading to process file segments concurrently
- Displays intermediate word-frequency counts for each thread
- Outputs a final consolidated word-frequency count

## Technologies Used
- Programming Language: Python 3
- Concurrency Model: Multithreading (threading module)
- Data Structures: Dictionary, Counter

## Requirements
- Python 3.8 or later

## How to Run the Program

### Step 1: Prepare the Input File
Create a text file (e.g., sample.txt) containing the text you want to analyze.

### Step 2: Execute the Program
Run the following command from the project directory:

```bash
python multithreaded_word_count.py sample.txt 3
```

Where:
- sample.txt is the input text file
- 3 is the number of segments (threads)

## Example Input
Operating systems manage concurrency using threads.
Threads allow programs to run concurrently.
Concurrency improves performance.

## Example Output
Each thread prints its intermediate word-frequency count. After all threads complete, the final consolidated word-frequency count is displayed.

## Notes
- Word counting is case-insensitive.
- Punctuation is treated as part of the word.
- Thread output order may vary due to concurrent execution.