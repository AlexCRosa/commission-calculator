# Capstone Project (Commissions Calculator)
### AutoDealer Pro
#### Commission Calculator
- Django-based commission tracking and approvals for commission sales (calculator, manager queue, dashboard).
- Uses MySQL for data storage and TOTP-based MFA for extra security.

What you need
- Python 3.11+ and Git
- MySQL running locally
- A shell (PowerShell on Windows, bash on Linux)

##### Before installation, a few configuration tips:
This project is set for production environment, so please modify accordingly if planning to run on a different environment type. 

Credentials should be stored in AWS Secrets Manager. see the following how the variables are defined:

- Required Credentials: 
    - `SECRET_KEY`: This is Django secret key
    - `DB_PASSWORD`: Database password
    - `SMTP_LOGIN`: Brevo account username
    - `SMTP_KEY`: SMPT key generated on Brevo's website 

- Database: adjust host, user, and database name to match your MySQL instance.

#### Procedures to generate the required credentials:
- Use the following one-liner command in terminal to generate a new secret key:
    ``` bash
    python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
    ```
- Database password created by the user.
- Visit the following webpage to generate a new user and password for brevo e-mail engine: [Create and Manage your SMTP Keys](https://help.brevo.com/hc/en-us/articles/7959631848850-Create-and-manage-your-SMTP-keys).


#### Quick install — Windows (PowerShell)
```powershell
# Clone and enter
git clone https://github.com/AlexCRosa/commission-calculator.git
cd commissions-calculator

# Create venv and install deps
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Migrate DB and create superuser
python manage.py migrate
python manage.py createsuperuser

# (Optional) Load sample data after migrations
mysql -h localhost -P 3306 -u root -p commissions_db < sample_data.sql

# Run the app
python manage.py runserver
```

#### Quick install — Linux (bash)
```bash
# Clone and enter
git clone https://github.com/AlexCRosa/commission-calculator.git
cd commissions-calculator

# Create venv and install deps
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Migrate DB and create superuser
python manage.py migrate
python manage.py createsuperuser

# (Optional) Load sample data after migrations
mysql -h localhost -P 3306 -u root -p commissions_db < sample_data.sql

# Run the app
python manage.py runserver
```
