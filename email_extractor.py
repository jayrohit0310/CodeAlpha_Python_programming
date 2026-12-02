
import os
import re
from datetime import datetime


# Folder and file paths
INPUT_FOLDER = "input"
OUTPUT_FOLDER = "output"

INPUT_FILE = os.path.join(INPUT_FOLDER, "emails.txt")
OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, "extracted_emails.txt")
REPORT_FILE = os.path.join(OUTPUT_FOLDER, "report.txt")


# Regular expression for email validation
EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'


# Create required folders
def create_folders():
    os.makedirs(INPUT_FOLDER, exist_ok=True)
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# Extract email addresses from text
def extract_emails():

    try:
        # Check whether input file exists
        if not os.path.exists(INPUT_FILE):
            print("\nError: Input file not found!")
            print(f"Please create the file: {INPUT_FILE}")
            return

        # Read input file
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            content = file.read()

        if not content.strip():
            print("\nThe input file is empty!")
            return

        # Find all email addresses
        emails = re.findall(EMAIL_PATTERN, content)

        # Remove duplicates while preserving original order
        unique_emails = []
        seen = set()

        for email in emails:
            email_key = email.lower()

            if email_key not in seen:
                unique_emails.append(email)
                seen.add(email_key)

        # Save extracted emails
        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            if unique_emails:
                for email in unique_emails:
                    file.write(email + "\n")
            else:
                file.write("No email addresses found.\n")

        # Generate extraction report
        report = f"""
========================================
       EMAIL EXTRACTION REPORT
========================================

Date and Time : {datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")}

Input File    : {INPUT_FILE}
Output File   : {OUTPUT_FILE}

Total Matches : {len(emails)}
Unique Emails : {len(unique_emails)}
Duplicates    : {len(emails) - len(unique_emails)}

Status        : Extraction Completed

========================================
"""

        with open(REPORT_FILE, "w", encoding="utf-8") as file:
            file.write(report)

        # Display results
        print("\n" + "=" * 40)
        print("       EMAIL EXTRACTION RESULTS")
        print("=" * 40)

        print(f"Total emails found : {len(emails)}")
        print(f"Unique emails      : {len(unique_emails)}")
        print(f"Duplicates removed : {len(emails) - len(unique_emails)}")

        print("\nExtracted Email Addresses:")

        if unique_emails:
            for number, email in enumerate(unique_emails, start=1):
                print(f"{number}. {email}")
        else:
            print("No email addresses found.")

        print("\nOutput saved successfully!")
        print(f"Emails : {OUTPUT_FILE}")
        print(f"Report : {REPORT_FILE}")
        print("=" * 40)

    except PermissionError:
        print("Error: Permission denied while accessing a file.")

    except OSError as error:
        print(f"File operation error: {error}")


# Main function
def main():

    print("\n" + "=" * 40)
    print("    PYTHON EMAIL EXTRACTOR")
    print("=" * 40)

    create_folders()
    extract_emails()


# Execute program
if __name__ == "__main__":
    main()
