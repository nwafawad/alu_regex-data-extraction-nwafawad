# Regex data extraction tool

A Python script that extracts data from text files using regular expressions. This tool can extract emails, URLs, phone numbers, credit card numbers, and hashtags from any text document.

## Features

- Email Extraction: Finds email addresses in various formats
- URL Detection: Finds URLs
- Phone Number Recognition: Extracts phone numbers in multiple formats
- Credit Card Detection: Identifies credit card numbers with various separators
- Hashtag Extraction: Identifies hashtags from social media content
- Error Handling: handling of file errors and invalid inputs

## Requirements

- Python 3
- No external dependencies (uses only standard library modules)

## Installation

1. Clone this repository:
   from the command line
   git clone https://github.com/nwafawad/alu_regex-data-extraction-nwafawad.git
   cd alu_regex-data-extraction-nwafawad
   

2. No additional installation required - uses Python standard library only.

## Usage

### Basic Usage

python3 regex.py <input_file>

### Example

python3 regex.py test_data.txt


### Command Line Arguments

- `<input_file>`: Path to the text file you want to analyze

## Sample Output

Extracted Emails:
user@example.com
firstname.lastname@company.co.uk

Extracted URLs:
https://www.example.com
https://subdomain.example.org/page

Extracted Phone Numbers:
123-456-7890
+1-555-123-4567

Extracted Credit Card Numbers:
1234 5678 9012 3456
1234-5678-9012-3456

Extracted Hashtags:
#example
#ThisIsAHashtag


## Supported patterns examples

### Email Addresses
user@example.com
firstname.lastname@company.co.uk

### URLs
https://www.example.comLinks to an external site.
https://subdomain.example.org/pageLinks to an external site.

### Phone Numbers
(123) 456-7890
123-456-7890
123.456.7890

### Credit Card Numbers
1234 5678 9012 3456
1234-5678-9012-3456

### Hashtags
#example
#ThisIsAHashtag

## File Structure


alu_regex-data-extraction-nwafawad/
 README.md           This file
 regex.py            Main extraction script
 test_data.txt       Sample test data file


## Functions Overview

- extract_emails(text): Extracts email addresses from text
- extract_urls(text): Extracts URLs from text
- extract_phone_numbers(text): Extracts phone numbers from text
- extract_credit_cards(text): Extracts credit card numbers from text
- extract_hashtags(text): Extracts hashtags from text
- main(): Main function that orchestrates the extraction process

## Error Handling

The script includes robust error handling for:
- Missing command line arguments: Shows usage instructions
- File not found: Displays clear error message with filename
- Invalid file permissions: Handles file access errors gracefully

## Use Cases

### Data Analysis
- Contact information extraction
- Document processing automation
- Web scraping data cleanup

## Limitations

1. URL Pattern: May capture extra characters after URLs
2. Phone Formats: Limited support for formats with parentheses or dots
3. False Positives: Some patterns may match unintended text

## Author

Nawaf Ahmed (nwafawad)