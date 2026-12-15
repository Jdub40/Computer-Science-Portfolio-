# Course Catalog Database

A C command-line coursework project that stores course records in a binary file using direct record access.

## Features
- Create, read, update and delete course records.
- Persistent binary storage using fseek, fread and fwrite.
- Duplicate and missing record detection.

## Run
```sh
make
./assign4
```
Enter C, R, U or D and follow the prompts. Ctrl-D exits. Use positive course numbers and credit hours, and schedules of up to three characters.

## Verification
Compiled with GCC -Wall -Wextra and exercised the CRUD lifecycle, including reading a deleted record. This educational implementation has limited input validation and is not production database software.
