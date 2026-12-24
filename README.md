# Gmail IMAP Reader

We all know someone with thousands of unread emails sitting in their inbox (my mom, for example, and don't even get me started on her unread text messages).

I originally wrote this script when I found myself in a similar situation. I had accumulated thousands of unread emails and could never seem to get to the bottom of them. Rather than manually going through each email, I figured there had to be a way to do this programmatically.

This Python script uses the Internet Message Access Protocol (IMAP) to retrieve and parse unread emails from Gmail. Whether you're trying to get through your inbox or want to access your emails programmatically for another project, this is a simple starting point.

## What it does

- Connects securely to Gmail's IMAP server.
- Retrieves unread emails from the inbox.
- Extracts the subject, sender, and plain-text body.
- Handles common character encoding issues.
- Displays the first 500 characters of each plain-text body in the terminal.
- Marks retrieved emails as read.

## Requirements

- Python 3
- A Gmail account
- Google 2-Step Verification
- A Google App Password

All dependencies are part of the Python standard library, so there is nothing else to install.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mrigankmaharana/gmail-imap-reader.git
cd gmail-imap-reader
```

Alternatively, you can download the repository as a ZIP file directly from GitHub.

### 2. Generate a Google App Password

Enable [2-Step Verification](https://myaccount.google.com/security) on your Google account and generate an [App Password](https://myaccount.google.com/apppasswords).

This allows the script to authenticate with Gmail without using your actual Google account password.

Some organization-managed Google accounts may restrict access to App Passwords.

### 3. Configure your credentials

The script uses environment variables to access your Gmail credentials rather than storing them directly in the source code.

**macOS / Linux**

```bash
export GMAIL_USERNAME="your_email@gmail.com"
export GMAIL_APP_PASSWORD="your_app_password"
```

**Windows (PowerShell)**

```powershell
$env:GMAIL_USERNAME = "your_email@gmail.com"
$env:GMAIL_APP_PASSWORD = "your_app_password"
```

These variables are accessed within the script using Python's `os` module:

```python
username = os.environ["GMAIL_USERNAME"]
password = os.environ["GMAIL_APP_PASSWORD"]
```

Make sure both variables are set before running the script. You will need to set them again if you open a new terminal session.

Do not share or commit your App Password to GitHub.

### 4. Run the script

> **Warning:** Running this script will mark retrieved emails as read in your Gmail inbox. It does not ask for confirmation before doing so.

From the same terminal session, run:

```bash
python main.py
```

Depending on your Python installation, you may need to use `python3` instead.

## Example Output

```text
Subject: Upcoming Meeting
From: example@gmail.com
Body: Hi, just wanted to follow up on our meeting tomorrow.
==================================================
```

## How it works

The script establishes an encrypted connection to Gmail's IMAP server using Python's `imaplib` library.

```python
mail = imaplib.IMAP4_SSL("imap.gmail.com")
```

After authentication, it selects the inbox and searches for unread emails using the `UNSEEN` flag.

```python
mail.select("inbox")
status, messages = mail.search(None, "(UNSEEN)")
```

The retrieved emails are then parsed using Python's `email` library to extract their headers and plain-text content. Additional decoding functions handle differences in character encoding across emails.

Once processing is complete, the connection to Gmail is closed.

## Troubleshooting

| Issue | Possible solution |
|---|---|
| `KeyError: GMAIL_USERNAME` | Set the username environment variable. |
| `KeyError: GMAIL_APP_PASSWORD` | Set the App Password environment variable. |
| Authentication failed | Make sure you are using a valid Google App Password rather than your regular password. |
| No output | Check whether your inbox contains any unread emails. |
| Python command not found | Make sure Python is installed and try using `python3`. |

## Things to keep in mind

- Only unread emails within the inbox are retrieved.
- HTML-only email bodies and attachments are not processed.
- Emails are displayed in the terminal rather than stored locally.
- The script runs once and does not continuously monitor the inbox.
- It does not distinguish between important emails and newsletters.
- Error handling and character encoding support are limited.

This is not meant to replace Gmail. I wrote it to solve a problem I had at the time, but the same approach could be extended to filter, categorize, or summarize emails depending on what you need.

## References

- [Python - imaplib](https://docs.python.org/3/library/imaplib.html)
- [Python - email](https://docs.python.org/3/library/email.html)
- [Google - App Passwords](https://support.google.com/accounts/answer/185833)

## License

This project is licensed under the [MIT License](LICENSE).
