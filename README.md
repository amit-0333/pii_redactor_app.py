# PII Redactor

A simple and interactive **Personally Identifiable Information (PII) Redaction Tool** built using Python and Streamlit. This application detects and hides sensitive information such as phone numbers, credit card numbers, email addresses, and Aadhaar numbers from text.

## Project Overview

The PII Redactor is designed to help protect sensitive information by identifying personal identifiers in text and replacing them with masking characters or predefined redaction labels.

Users can enter their own text or choose from predefined sample inputs. They can also select which types of sensitive information they want to hide through customizable sidebar settings.

The application displays the original and redacted text side by side, provides a summary of detected information, and allows users to download the redacted text.

## Live Application Features

- **Phone Number Redaction:** Detects 10-digit Indian mobile numbers starting with 6, 7, 8, or 9.
- **Credit Card Redaction:** Detects exactly 16-digit card numbers.
- **Email Redaction:** Detects email addresses using regular expressions.
- **Aadhaar Redaction:** Detects exactly 12-digit Aadhaar numbers.
- **Custom Text Input:** Allows users to enter their own text for processing.
- **Sample Inputs:** Includes two predefined sample texts for testing.
- **Customizable Settings:** Independently enable or disable each PII detection option.
- **Side-by-Side Comparison:** Displays original and redacted text together.
- **Redaction Summary:** Shows the number of detected items for each PII category.
- **Download Option:** Allows users to download the redacted text as a `.txt` file.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application interface |
| Regular Expressions (re) | Detecting and redacting sensitive information |

## Project Structure

```text
PII-Redactor/
│
├── pii_redactor_app.py    # Main Streamlit application
│
└── README.md              # Project documentation
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/amit-0333/pii_redactor_app.py.git
```

### 2. Navigate to the Project Directory

```bash
cd pii_redactor_app.py
```

### 3. Install Dependencies

```bash
pip install streamlit
```

### 4. Run the Application

```bash
streamlit run pii_redactor_app.py
```

The application will open automatically in your default browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

## How to Use

1. Launch the application using Streamlit.
2. Select the types of sensitive information you want to redact from the sidebar.
3. Choose an input method:
   - Type my own text
   - Sample 1
   - Sample 2
4. Enter or select the text you want to process.
5. Click the **Redact PII** button.
6. View the original and redacted text side by side.
7. Check the summary to see how many items were detected.
8. Download the redacted text using the download button.

## Redaction Examples

| PII Type | Original Value | Redacted Value |
|---|---|---|
| Phone Number | 9876543210 | ********** |
| Credit Card | 4111111111111111 | **************** |
| Email | user@gmail.com | [EMAIL REDACTED] |
| Aadhaar | 123456789012 | ************ |

## Application Output

After processing the input, the application displays:

- **Original:** The text entered by the user.
- **Redacted:** The text after hiding detected sensitive information.
- **Summary:** Individual counts for phone numbers, credit cards, emails, and Aadhaar numbers.
- **Download:** An option to download the redacted text.

## Limitations

- Phone number detection is limited to 10-digit numbers starting with 6, 7, 8, or 9.
- Credit card detection supports exactly 16 consecutive digits.
- Aadhaar detection supports exactly 12 consecutive digits.
- Email detection uses regular expressions and may not cover every valid email format.
- The application uses pattern-based detection rather than advanced NLP or machine learning.
- The application currently supports text input and does not include direct document or PDF uploads.

## Future Improvements

- Support additional PII categories such as names, addresses, and passport numbers.
- Add document and PDF upload functionality.
- Improve detection accuracy for different phone number and credit card formats.
- Integrate NLP-based Named Entity Recognition (NER).
- Add support for multiple languages.
- Provide downloadable redaction reports.

## Author

**Amit Kumar**

- GitHub: [amit-0333](https://github.com/amit-0333)
- Repository: [PII Redactor](https://github.com/amit-0333/pii_redactor_app.py/tree/main)

## License

This project is intended for educational and learning purposes.
