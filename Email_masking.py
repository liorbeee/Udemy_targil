# The email addresses in the ticket export.
# The tests also try other values here, so keep this line.
emails = ["maria.scott@gmail.com", "sam99@web.de", "j@outlook.com", "kumar.raj@support.company.de"]

# Your code below: mask every address in masked_emails, then print each one on its own line.
masked_emails = []
for mail in emails:
    local, domain = mail.split("@", 1)
    if len(local) == 1:
        masked_local = "*"
    else:
        masked_local = local[0] + "*" * (len(local) - 1)
    masked_emails.append(f"{masked_local}@{domain}")

print("\n".join(masked_emails))
