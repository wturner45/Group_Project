# Group 3 Vet Appointment Scheduler

## Run the Django database locally

From the repository root in PowerShell, run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Open [Django admin](http://127.0.0.1:8000/admin/). Create a user with the owner's name, then add an owner profile with their address and phone number. Each owner profile is a client record and can have multiple pets. To schedule a visit, add an appointment, select the pet, and enter the appointment date, time, and reason.
