\# CryptoBOM-Guard



\*\*Automated Cryptographic Inventory \& Crypto-Agility Engine\*\*



Cyber Security Internship Project – Infotact Solutions



\## Project Overview

CryptoBOM-Guard is a learning project designed to discover cryptographic algorithms in source code and binary files, fingerprint TLS configurations, and generate a Cryptographic Bill of Materials (CBOM).



\## Modules



\### 1. Static Source Code Discovery

\- Python source code parsing using AST.

\- Java source code scanning.

\- Detection of cryptographic algorithms such as AES, DES, RSA, MD5 and SHA.

\- Basic key size detection.



\### 2. TLS Fingerprinter

\- TLS version detection.

\- TLS cipher suite identification.

\- SSL/TLS certificate information.



\### 3. CBOM Engine

\- Generates CycloneDX 1.6 compatible CBOM JSON.

\- Records cryptographic algorithm information.

\- Validates generated JSON against the CycloneDX schema.



\### 4. Binary Signature Engine

\- Scans binary files for known cryptographic signatures.

\- Detects AES S-Box, SHA-256 and MD5 constants.

\- Reports signature occurrences and byte positions.



\## Technologies Used

\- Python

\- Java

\- Rust

\- Go

\- CycloneDX

\- JSON Schema

\- Git and GitHub



\## Project Status

Individual modules are under development and testing. Some components are prototypes, and further integration is pending.



\## Learning Objective

To understand cryptographic discovery, TLS fingerprinting, binary signature analysis, CBOM generation, and crypto-agility.

