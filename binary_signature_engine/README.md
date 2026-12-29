## Signature Categories

| Signature | Category |
|---|---|
| AES S-Box | INFORMATIONAL |
| SHA-256 Constant | INFORMATIONAL |
| MD5 Constant | REVIEW REQUIRED |

These categories are preliminary indicators, not a complete security assessment.o

## Signature Categories

| Signature | Category |
|---|---|
| AES S-Box | INFORMATIONAL |
| SHA-256 Constant | INFORMATIONAL |
| MD5 Constant | REVIEW REQUIRED |

These categories are preliminary indicators, not a complete security assessment.# CryptoBOM-Guard – Binary Signature Engine

## Project Overview
The Binary Signature Engine is a part of the CryptoBOM-Guard project. It scans binary files to identify selected cryptographic byte patterns.

## Features
- Reads binary files.
- Checks for predefined cryptographic byte signatures.
- Detects AES S-Box, SHA-256 and MD5 constants.
- Displays the number of occurrences.
- Shows the byte positions where signatures are found.
- Handles file reading errors.

## Technologies Used
- Rust Programming Language
- Cargo

## How It Works
The engine reads the given binary file and compares its byte sequences with predefined signature patterns. If a matching pattern is found, it displays the signature name, occurrence count and byte position.

## Build Check
To check whether the Rust code compiles successfully, run:

```bash
cargo check
```

## Usage
After running in an approved environment, the program can be used with a binary file path:

```bash
cargo run -- path/to/binary_file
```

## Important Note
This engine uses basic byte-pattern matching. A detected signature is only an indication and does not prove that the corresponding cryptographic algorithm is being used.

## Project
**CryptoBOM-Guard: Automated Cryptographic Inventory & Crypto-Agility Engine**

## Signature Categories

| Signature | Category |
|---|---|
| AES S-Box | INFORMATIONAL |
| SHA-256 Constant | INFORMATIONAL |
| MD5 Constant | REVIEW REQUIRED |

These categories are preliminary indicators, not a complete security assessment.
