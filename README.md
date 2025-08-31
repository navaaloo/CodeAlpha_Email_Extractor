# 📧 Email Extractor (Python)

Automates extracting **all email addresses** from a `.txt` file and saves them to another file.  
Clean, reliable, and easy to demo.

## 🔑 Key Points
- **Regex (`re`)** for accurate email matching
- **File handling** with safe UTF-8 reading & error handling
- **`os`** for robust path handling and folder creation
- No third-party packages required

---

## 📂 Project Structure
email-extractor/
├─ email_extractor.py
├─ input.txt
└─ emails.txt (auto-created after running)

---

## ▶️ How to Run (Terminal)
1. Put your text in `input.txt`
2. Run:
   ```bash
   python email_extractor.py
python email_extractor.py -i input.txt -o emails.txt
Output: emails.txt (unique, sorted list of emails)
🧪 Example

input.txt

Contact us at support@example.com or sales@example.org.
Also email admin@mydomain.net for help.


emails.txt

admin@mydomain.net
sales@example.org
support@example.com