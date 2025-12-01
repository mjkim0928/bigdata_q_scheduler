import random
import os
import time

FILENAME = "input_word.txt"
TARGET_SIZE_GB = 0.3
TARGET_SIZE_BYTES = TARGET_SIZE_GB * 1024 * 1024 * 1024

VOCABULARY = [
    "hadoop", "spark", "scheduler", "optimization", "reinforcement", "learning",
    "q-learning", "agent", "environment", "state", "action", "reward",
    "policy", "cluster", "node", "resource", "manager", "container",
    "cpu", "memory", "disk", "network", "bandwidth", "latency",
    "throughput", "bottleneck", "performance", "evaluation", "experiment",
    "configuration", "parameter", "tuning", "classification", "similarity",
    "euclidean", "distance", "curve", "utilization", "first", "fair",
    "capacity", "fifo", "queue", "job", "task", "mapreduce", "yarn",
    "hdfs", "block", "replica", "name", "data", "processing", "bigdata",
    "analysis", "insight", "distributed", "parallel", "computing", "cloud",
    "algorithm", "logic", "structure", "function", "variable", "constant",
    "loop", "if", "else", "python", "java", "scala", "c++", "go",
    "a", "is", "the", "of", "and", "to", "in", "it", "for", "on", "with",
]

def generate_file():
    start_time = time.time()
    current_size = 0
    
    CHUNK_SIZE = 10000
    
    print(f"Generating {TARGET_SIZE_GB}GB text file: {FILENAME} ...")
    
    with open(FILENAME, 'w', encoding='utf-8') as f:
        while current_size < TARGET_SIZE_BYTES:
            selected_words = random.choices(VOCABULARY, k=CHUNK_SIZE)
            line = " ".join(selected_words) + "\n"
            
            f.write(line)
            
            current_size += len(line.encode('utf-8'))
            
            if current_size % (100 * 1024 * 1024) < len(line.encode('utf-8')) * 2:
                progress = (current_size / TARGET_SIZE_BYTES) * 100
                print(f"Progress: {progress:.2f}% ({current_size / (1024*1024):.2f} MB)")

    end_time = time.time()
    print(f"\nDone! File created: {FILENAME}")
    print(f"Total size: {os.path.getsize(FILENAME) / (1024*1024*1024):.2f} GB")
    print(f"Elapsed time: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    generate_file()