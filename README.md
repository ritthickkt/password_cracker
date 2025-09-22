# Password Excel Cracker

A Python script that attempts to crack password-protected Excel files using a dictionary attack with a provided password list.

## Description

This tool attempts to decrypt password-protected Excel (.xlsx) files by testing passwords from a text file. It uses the `msoffcrypto` library to handle encrypted Office documents and `openpyxl` to verify successful decryption.

## Features

- Supports multiple Excel files simultaneously
- Dictionary-based password cracking
- Clean output showing successful cracks and failures
- Handles various encoding issues in password files
- Graceful error handling for corrupted files

## Requirements

- Python 3.6+
- Required Python packages:
  ```
  openpyxl
  msoffcrypto-tool
  ```

## Installation

1. Clone or download this repository
2. Install required dependencies:
   ```bash
   pip install openpyxl msoffcrypto-tool
   ```

## Usage

1. Place your password-protected Excel files in the same directory as the script:
   - `doc1.xlsx` through `doc9.xlsx`

2. Create a password file named `idk.txt` with one password per line:
   ```
   password123
   admin
   123456
   qwerty
   ```

3. Run the script:
   ```bash
   python3 password_excel.py
   ```

## File Structure

```
password_cracker/
├── password_excel.py    # Main script
├── idk.txt             # Password dictionary file
├── doc1.xlsx           # Target Excel files
├── doc2.xlsx
├── ...
└── doc9.xlsx
```

## Output

The script will display:
- Progress for each file being tested
- Success messages with the correct password when found
- Failure messages for files that couldn't be cracked

Example output:
```
Trying to crack ./doc1.xlsx...
SUCCESS! Password for ./doc1.xlsx is: password123
Trying to crack ./doc2.xlsx...
Could not crack ./doc2.xlsx using given passwords
```

## Customization

To modify the target files or password file, edit these variables in the script:
```python
files = [file1, file2, file3, ...]  # Add/remove file paths
password_file = "./idk.txt"         # Change password file path
```

## Limitations

- Only supports .xlsx files (Excel format)
- Performance depends on password list size and file count
- Does not perform advanced password generation or mutation

## Security Note

This tool is intended for educational purposes and legitimate password recovery of your own files. Do not use this tool on files you do not own or have explicit permission to test.

## Troubleshooting

**"Password file not found"**: Ensure `idk.txt` exists in the same directory as the script.

**"File is not a zip file"**: The Excel file may be corrupted or use an unsupported format.

**Import errors**: Install required packages using pip:
```bash
pip install openpyxl msoffcrypto-tool
```
