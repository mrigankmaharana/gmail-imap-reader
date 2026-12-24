import imaplib
import email
from email.header import decode_header
import os

# Gmail login credentials

username = os.environ["GMAIL_USERNAME"]
password = os.environ["GMAIL_APP_PASSWORD"]

# Connect to the Gmail IMAP server
mail = imaplib.IMAP4_SSL("imap.gmail.com")

# Login to your Gmail account
mail.login(username, password)

# Select the mailbox you want to check (inbox)
mail.select("inbox")

# Search for all unread emails
status, messages = mail.search(None, '(UNSEEN)')

# Convert the result into a list of email IDs
email_ids = messages[0].split()

# Function to decode email subjects and addresses
def decode_str(s):
    decoded_bytes, charset = decode_header(s)[0]
    if charset is None or charset.lower() == 'unknown-8bit':
        charset = 'utf-8'  # Default to utf-8 if charset is unknown
    if isinstance(decoded_bytes, bytes):
        try:
            return decoded_bytes.decode(charset if charset else 'utf-8')
        except (LookupError, UnicodeDecodeError):
            # Fallback to decoding with 'utf-8' and ignore errors
            return decoded_bytes.decode('utf-8', errors='ignore')
    return decoded_bytes  # If it's already a string, return it as is

# Function to safely decode email payloads
def safe_decode(payload):
    if isinstance(payload, bytes):
        try:
            return payload.decode('utf-8')
        except UnicodeDecodeError:
            try:
                return payload.decode('iso-8859-1')
            except UnicodeDecodeError:
                try:
                    return payload.decode('windows-1252')
                except UnicodeDecodeError as e:
                    print("Error decoding body:", e)
                    return payload.decode('utf-8', errors='ignore')
    return payload  # If it's already a string, return it as is

# Process emails
for email_id in email_ids:
    # Fetch the email by ID
    status, msg_data = mail.fetch(email_id, "(RFC822)")

    for response_part in msg_data:
        if isinstance(response_part, tuple):
            # Parse the email content
            msg = email.message_from_bytes(response_part[1])
            
            # Decode the email subject
            subject = decode_str(msg["Subject"])

            # Decode the sender's email address
            from_ = decode_str(msg.get("From"))

            # Print subject and sender
            print("Subject:", subject)
            print("From:", from_)

            # If the email message is multipart
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    content_disposition = str(part.get("Content-Disposition"))

                    if content_type == "text/plain" and "attachment" not in content_disposition:
                        try:
                            # Decode and print the email body
                            body = safe_decode(part.get_payload(decode=True))
                            print("Body:", body[:500])  # Print first 500 characters of the body
                        except Exception as e:
                            print("Error processing body:", e)
            else:
                content_type = msg.get_content_type()
                body = safe_decode(msg.get_payload(decode=True))
                if content_type == "text/plain":
                    print("Body:", body[:500])  # Print first 500 characters of the body

            print("="*50)

    # Mark the email as read
    mail.store(email_id, '+FLAGS', '\\Seen')

# Close the connection and logout
mail.close()
mail.logout()
