NM FASHION MEMBERSHIP WEBSITE — STARTER PACKAGE

WHAT IT DOES
- Public membership registration form
- Stores member records in a SQLite database file (members.db)
- Automatically creates IDs: NM0001, NM0002, ...
- 1-year validity date is calculated from the registration date
- Private admin login and member list
- Admin can mark members Active or Inactive

IMPORTANT
This is a starter website, not yet a live public website. It must be deployed to a hosting service before customers can access it online.
SQLite database storage is suitable for a small starter deployment. For production hosting, choose a host with persistent disk storage or migrate to a managed database.
The ₹151 payment is NOT collected online. The shop must confirm payment manually.
Lucky draw entries/prizes are not automated; publish clear rules and prize details before running a draw.

RUN LOCALLY
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Run: pip install -r requirements.txt
4. Set an admin password before starting:
   Windows PowerShell: $env:ADMIN_PASSWORD="YourStrongPassword"
   macOS/Linux: export ADMIN_PASSWORD="YourStrongPassword"
5. Set a secret key:
   Windows PowerShell: $env:SECRET_KEY="a-long-random-secret"
   macOS/Linux: export SECRET_KEY="a-long-random-secret"
6. Run: python app.py
7. Open http://127.0.0.1:5000
8. Admin page: http://127.0.0.1:5000/admin/login

BEFORE GOING LIVE
- Change ADMIN_PASSWORD and SECRET_KEY to strong unique values.
- Use HTTPS.
- Configure persistent database storage and regular backups.
- Add your shop address/contact details and final terms.
- Ask a trusted adult/qualified developer to help deploy and protect customer phone/address data.

CONTACT DETAILS
Public WhatsApp and call number displayed on the membership page: 9395433499.
