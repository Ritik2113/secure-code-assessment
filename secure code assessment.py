[09-08-2026 17:42] Ritik Chota Bhai: import re
import hashlib
import secrets
import sqlite3
import os


# -------------------------------------------------
# SAMPLE APPLICATION
# -------------------------------------------------

class SecureCodeAssessment:

    def init(self):
        self.vulnerabilities = []

    # Check for hardcoded passwords
    def check_hardcoded_password(self, code):
        pattern = r'password\s*=\s*["\'][^"\']+["\']'

        if re.search(pattern, code, re.IGNORECASE):
            self.vulnerabilities.append({
                "type": "Hardcoded Password",
                "severity": "HIGH",
                "description": "A password is directly stored in the source code.",
                "recommendation": "Use environment variables or a secure secret manager."
            })

    # Check for weak hashing
    def check_weak_hashing(self, code):
        if "md5" in code.lower() or "sha1" in code.lower():
            self.vulnerabilities.append({
                "type": "Weak Hashing Algorithm",
                "severity": "HIGH",
                "description": "MD5/SHA1 is used for security-sensitive hashing.",
                "recommendation": "Use a modern password hashing algorithm such as bcrypt, scrypt or Argon2."
            })

    # Check for SQL query concatenation
    def check_sql_injection(self, code):
        pattern = r'execute\s*\(\s*["\'].*\+'

        if re.search(pattern, code, re.IGNORECASE):
            self.vulnerabilities.append({
                "type": "Possible SQL Injection",
                "severity": "CRITICAL",
                "description": "SQL query appears to be constructed using string concatenation.",
                "recommendation": "Use parameterized SQL queries."
            })

    # Check for eval()
    def check_eval(self, code):
        if re.search(r'\beval\s*\(', code):
            self.vulnerabilities.append({
                "type": "Dangerous eval() Usage",
                "severity": "HIGH",
                "description": "eval() can execute dynamically supplied code.",
                "recommendation": "Avoid eval() and use safer alternatives."
            })

    # Check for weak passwords
    def check_weak_passwords(self, code):
        weak_passwords = [
            "123456",
            "password",
            "admin",
            "12345678",
            "qwerty"
        ]

        for password in weak_passwords:
            if password in code.lower():
                self.vulnerabilities.append({
                    "type": "Weak Password",
                    "severity": "MEDIUM",
                    "description": f"Weak password '{password}' detected.",
                    "recommendation": "Use strong, unique passwords and enforce password policies."
                })
                break

    # Run all security checks
    def analyze(self, code):

        self.vulnerabilities.clear()

        self.check_hardcoded_password(code)
        self.check_weak_hashing(code)
        self.check_sql_injection(code)
        self.check_eval(code)
        self.check_weak_passwords(code)

        return self.vulnerabilities


# -------------------------------------------------
# REPORT
# -------------------------------------------------

def display_report(vulnerabilities):

    print("\n")
    print("=" * 70)
    print("             SECURE CODE ASSESSMENT REPORT")
    print("=" * 70)

    if not vulnerabilities:
        print("\nNo obvious vulnerabilities detected.")
        return

    print(f"\nTotal Issues Found: {len(vulnerabilities)}\n")

    for number, issue in enumerate(vulnerabilities, start=1):

        print("-" * 70)
        print(f"Issue {number}")
        print("-" * 70)

        print("Type           :", issue["type"])
        print("Severity       :", issue["severity"])
        print("Description    :", issue["description"])
        print("Recommendation :", issue["recommendation"])

    print("\n" + "=" * 70)


# -------------------------------------------------
# MAIN PROGRAM
# -------------------------------------------------

def main():
[09-08-2026 17:42] Ritik Chota Bhai: print("=" * 70)
    print("              PYTHON SECURE CODE ASSESSMENT")
    print("=" * 70)

    # Sample application code for assessment
    sample_code = '''
password = "123456"
username = "admin"

import hashlib

password_hash = hashlib.md5(password.encode()).hexdigest()

user_input = input("Enter ID: ")

query = "SELECT * FROM users WHERE id = " + user_input

result = database.execute(query)

eval(user_input)
'''

    print("\nAnalyzing application source code...")

    scanner = SecureCodeAssessment()

    vulnerabilities = scanner.analyze(sample_code)

    display_report(vulnerabilities)


if name == "main":
    main()