import argparse
from pathlib import Path
from rich.console import Console
import sys
import math

def calculate_entrophy(file):
    file_bytes = [0] * 256
    total_bytes = 0

    try:
        with open(file, 'rb') as f:
            while chunk := f.read(32768):
                for byte in chunk:
                    file_bytes[byte] += 1
                    total_bytes += 1
    except (PermissionError, OSError) as error:
        console.print('[red] Cant analyze the file')
        return None

    if total_bytes == 0:
        console.print('[yellow] The file is empty')

    entropy = 0
    for count in file_bytes:
        if count > 0:
            probability = count / total_bytes
            entropy -= probability * math.log2(probability)

    return entropy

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