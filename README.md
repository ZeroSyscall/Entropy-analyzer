# Entropy-analyzer
Python CLI to compute file entropy for malware packing/obfuscation detection

## Overview

File entropy is a measure of randomness in data. Files with high entropy (close to 8.0) typically contain compressed, encrypted, or packed data, common indicators of obfuscation in malware samples. Files with low entropy (close to 0) typically contain plain text or uncompressed data.

This tool analyzes a file's entropy and provides an immediate visual assessment:
- **High entropy (> 7.5)**: Likely packed/encrypted
- **Medium entropy (3.0 - 7.5)**: Mixed content or some compression
- **Low entropy (< 3.0)**: Likely uncompressed text or structured data

## Installation

### Requirements
- Python 3.8+

### Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python file_entropy.py <file_path>
```

### Example 

![Output tabella](assets/output.png)

## How It Works

The tool:
1. Reads the file in 32KB chunks (efficient memory usage for large files)
2. Counts the frequency of each byte value (0-255)
3. Calculates Shannon entropy using the formula: H = -Σ(p_i * log₂(p_i))
4. Normalizes the result to a 0-8.0 scale
5. Displays the result with interpretation

## Entropy Interpretation

| Entropy Range | Interpretation |
|---|---|
| 0.0 - 3.0 | Low entropy |
| 3.0 - 7.5 | Medium entropy |
| 7.5 - 8.0 | High entropy  |


## License

Distributed under the MIT License. See the `LICENSE` file for details.