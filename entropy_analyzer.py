import argparse
from pathlib import Path
from rich.console import Console
import sys
import math

def calculate_entrophy(file):
    file_bytes = {}
    file_bytes = dict()
    total_bytes = 0
    for i in range(256):
        file_bytes[i] = 0

    try:
        with open(file, 'rb') as f:
            while single_byte := f.read(1):
                file_bytes[single_byte[0]] += 1
                total_bytes += 1
    except (PermissionError, OSError) as error:
        console.print('[red] Cant analyze the file')
        return None

    probabilities = dict()
    for nbyte, count in file_bytes.items():
        probabilities[nbyte] = count / total_bytes

    entropy = 0
    for i in range(256):
        entropy += probabilities[i] * math.log2(probabilities[i])
    return -1 * entropy

console = Console()     

parser = argparse.ArgumentParser()
parser.add_argument('file', type=str)

args = parser.parse_args()
file_path = Path(args.file)

if not file_path.is_file():
    console.print('[red] The selected path is not a file')
    sys.exit(0)
else:
    print(calculate_entrophy(file_path))