import re
import streamlit as st


# Redaction functions (one for each type of PII) 

def redact_phone(text):
    # 10 digit number starting with 6, 7, 8 or 9
    pattern = r'\b[6-9][0-9]{9}\b'
    found = re.findall(pattern, text)
    new_text = re.sub(pattern, '**********', text)
    return new_text, len(found)


def redact_card(text):
    # exactly 16 digits
    pattern = r'\b[0-9]{16}\b'
    found = re.findall(pattern, text)
    new_text = re.sub(pattern, '****************', text)
    return new_text, len(found)


def redact_email(text):
    # something@something.com
    pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
    found = re.findall(pattern, text)
    new_text = re.sub(pattern, '[EMAIL REDACTED]', text)
    return new_text, len(found)


def redact_aadhaar(text):
    # exactly 12 digits
    pattern = r'\b[0-9]{12}\b'
    found = re.findall(pattern, text)
    new_text = re.sub(pattern, '************', text)
    return new_text, len(found)


# Sample texts 

sample1 = "Customer: Priya Menon\nPhone: 8800123456\nEmail: priya.menon@gmail.com\nCard: 4111111111111111\nFeedback: Great product!"
sample2 = "Order placed by 9911223344. Card used: 5500005555555559. Aadhaar: 987612345678. Contact info@shop.in for help."


# Page layout 

st.title("PII Redactor")
st.write("Hide sensitive data like phone numbers, cards, emails and Aadhaar.")

# Sidebar: choose which PII types to hide
st.sidebar.header("Settings")
hide_phone = st.sidebar.checkbox("Hide phone numbers", value=True)
hide_card = st.sidebar.checkbox("Hide credit cards", value=True)
hide_email = st.sidebar.checkbox("Hide emails", value=True)
hide_aadhaar = st.sidebar.checkbox("Hide Aadhaar numbers", value=True)

# Choose where the text comes from
choice = st.radio("Choose input:", ["Type my own text", "Sample 1", "Sample 2"])

if choice == "Sample 1":
    start_text = sample1
elif choice == "Sample 2":
    start_text = sample2
else:
    start_text = ""

user_text = st.text_area("Enter your text here:", value=start_text, height=150)


#  Redact button 

if st.button("Redact PII"):

    if user_text.strip() == "":
        st.warning("Please enter some text first.")
    else:
        result = user_text
        phone_count = 0
        card_count = 0
        email_count = 0
        aadhaar_count = 0

        # Apply only the options the user ticked
        if hide_phone:
            result, phone_count = redact_phone(result)
        if hide_card:
            result, card_count = redact_card(result)
        if hide_email:
            result, email_count = redact_email(result)
        if hide_aadhaar:
            result, aadhaar_count = redact_aadhaar(result)

        total = phone_count + card_count + email_count + aadhaar_count

        # Show original and redacted side by side
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Original")
            st.code(user_text)
        with col2:
            st.subheader("Redacted")
            st.code(result)

        # Show summary counts
        st.subheader("Summary")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Phones", phone_count)
        c2.metric("Cards", card_count)
        c3.metric("Emails", email_count)
        c4.metric("Aadhaar", aadhaar_count)

        if total == 0:
            st.info("No sensitive data found.")
        else:
            st.success("Total items redacted: " + str(total))

        # Download the redacted text
        st.download_button("Download redacted text", result, file_name="redacted.txt")
