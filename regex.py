import re
import sys


def extract_emails(text):
    """
    Extracts email addresses from the given text.
    Args: text (str): The input text containing email addresses.
    """
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(email_pattern, text)
    #return a list of all email addresses found in the text
def extract_urls(text):
    """
    Extracts URLs from the given text.
    Args: text (str): The input text containing URLs.
    """
    url_pattern = r'https?://[^\s]+'
    return re.findall(url_pattern, text)
    #return a list of all URLs found in the text
def extract_phone_numbers(text):
    """
    Extracts phone numbers from the given text.
    Args: text (str): The input text containing phone numbers.
    """
    phone_pattern = r'(?:\+?\d{10,12}|\(?\d{3}\)?[ .-]?\d{3}[ .-]?\d{4,6})'
    return re.findall(phone_pattern, text)
    #return a list of all phone numbers found in the text
def extract_credit_cards(text):
    """
    Extracts credit card numbers from the given text.
    Args: text (str): The input text containing credit card numbers.
    """
    credit_card_pattern = r'\b(?:\d[ -]*?){13,16}\b'
    return re.findall(credit_card_pattern, text)
    #return a list of all credit card numbers found in the text

def extract_hashtags(text):
    """
    Extracts hashtags from the given text.
    Args: text (str): The input text containing hashtags.
    """
    hashtag_pattern = r'#\w+'
    return re.findall(hashtag_pattern, text)
    #return a list of all hashtags found in the text


def main():
    if len(sys.argv) != 2:
        print("Usage: python regex.py <input_file>")
        sys.exit(1)
    """
    checks if the user provided the correct number of arguments
    and exits with an error message if not.
    """
    input_file = sys.argv[1]

    try:
        with open(input_file, 'r') as file:
            text = file.read()
        #reads the content of the input file
        emails = extract_emails(text) #extracts emails from the text
        urls = extract_urls(text) #extracts urls from the text
        phone_numbers = extract_phone_numbers(text) #extracts phone numbers from the text
        credit_cards = extract_credit_cards(text) #extracts credit card numbers from the text
        hashtags = extract_hashtags(text) #extracts hashtags from the text

        print("Extracted Emails:")
        for email in emails:
            """
            loops through the list of extracted emails and prints each one.
            """
            print(email)

        print("\nExtracted URLs:")
        for url in urls:
            """
            loops through the list of extracted URLs and prints each one.
            """
            print(url)

        print("\nExtracted Phone Numbers:")
        for phone in phone_numbers:
            """
            loops through the list of extracted phone numbers and prints each one.
            """
            print(phone)

        print("\nExtracted Credit Card Numbers:")
        for card in credit_cards:
            """
            loops through the list of extracted credit card numbers and prints each one.
            """
            print(card)

        print("\nExtracted Hashtags:")
        for hashtag in hashtags:
            """
            loops through the list of extracted hashtags and prints each one.
            """
            print(hashtag)

    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        sys.exit(1)

if __name__ == "__main__":
    main()