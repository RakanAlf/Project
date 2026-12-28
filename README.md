# Python Encryption and Decryption Program

A command-line Python application originally developed by Rakan Alfawzan in 2022 for the AP Computer Science Principles Create Performance Task.

## Overview

The program transforms text using an integer key. Each character is converted to its Unicode code point with `ord()`, shifted by the key, and converted back to a character with `chr()`. Decryption reverses the shift using the same key. This is an educational character-shift cipher, similar in concept to a Caesar cipher but without alphabet wrapping.

## Features

- Encrypt or decrypt text using an integer key.
- Immediately decrypt a newly encrypted message to recover the original text.
- Store encrypted messages in a list for the current session.
- Display the encrypted message history when exiting.
- Validate the main menu selection.

## Technologies and concepts

Python 3, functions and parameters, lists, iteration, conditional logic, user input, and Unicode character transformations.

## Running locally

No third-party dependencies are required. With Python 3 installed, run:

```bash
python3 encryption.py
```

Select `E` to encrypt, `D` to decrypt, or `X` to exit. Enter a message and an integer key when prompted.

### Example

| Operation | Message | Key | Result |
| --- | --- | --- | --- |
| Encrypt | `Hello` | `3` | `Khoor` |
| Decrypt | `Khoor` | `3` | `Hello` |

## Limitations

This is an introductory programming project, not a secure encryption tool. It does not wrap letters within the alphabet, validate numeric keys or Unicode bounds, or persist messages between sessions. The original input-handling behavior is retained, including its limitations when an invalid exit confirmation is entered. Do not use it to protect sensitive information.

## Project history

Originally created in 2022. The source in this repository was reconstructed from the original AP submission PDF in December 2026, with indentation, spacing, and PDF line wrapping normalized for readability. The original program logic was retained. This README was added for the portfolio release.
