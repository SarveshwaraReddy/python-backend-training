# HRMS Enterprise Automation Module Documentation

This module provides enterprise-level automation, auditing, security, logging, and analytical capabilities for the Acme Corporation HRMS application built with Django.

---

## 1. Architecture & Features

### Module 1: Django Signals & Profile Automation
- **Model Events**: Employs model signals (`pre_save`, `post_save`, `pre_delete`) to automate operations:
  - **Employee Creation**: Automatically spawns an `EmployeeProfile` with extended fields (address, emergency contact, blood group, bio, photo). It creates an initial creation `AuditLog` storing the employee's joining date, and fires a background Celery task (`send_welcome_email`) to email the welcome notification.
  - **Employee Update**: Automatically detects and compares changes in the `salary` and `department` fields. If differences exist, it writes an audit trail entry logging the previous and new values.
  - **Employee Deletion**: Before an employee is removed, a `pre_delete` signal serializes their full database fields to a JSON file inside `logs/archive/employee_<id>.json`, and creates a delete `AuditLog` entry.
  - **Department Creation**: Writes an audit log capturing the name and details of any new department.

---

### Module 2: Custom Middleware
Processes every incoming request and outgoing response:
1. **IPRestrictionMiddleware**: Reads client IP addresses. If an IP matches a record in the `BlockedIP` table, it logs a warning in `logs/security.log` and immediately returns a customized 403 Forbidden page.
2. **ResponseTimeMiddleware**: Starts a timer at request receipt and stops it at response generation. If response processing exceeds **500 ms**, it issues a warning in `logs/application.log`.
3. **RequestLoggingMiddleware**: Captures the URL, HTTP method, client IP, authenticated user, status code, and processing time, writing entries to `logs/request.log`.

---

### Module 3: Custom Management Commands
1. **`python manage.py seed_data`**:
   - Atomic transaction seeding.
   - Creates 15 corporate skills.
   - Generates 10 Departments.
   - Generates 20 Managers (User accounts with `role=MANAGER` + matching `Employee` profiles).
   - Generates 100 Employees (User accounts with `role=EMPLOYEE` + matching `Employee` profiles).
2. **`python manage.py generate_reports`**:
   - Pulls database aggregates.
   - Computes: Employee Headcount Summary, Department Headcount Distribution, and Salary Statistics (Budget, Average, Min/Max).
   - Saves formatted reports in `reports/summary_report_<timestamp>.txt`.
3. **`python manage.py deactivate_inactive_users`**:
   - Identifies User accounts inactive for more than 180 days (checked via `last_login` or `date_joined`).
   - Disables access (`is_active = False`) and marks their corresponding Employee status as `inactive`.
   - Saves the deactivation log to `reports/deactivated_users_report_<timestamp>.txt`.

---

### Module 4: Logging Infrastructure
A customized file-based logging pipeline configured in `settings.py`:
- `logs/application.log`: Logs general application flow, processes, and system warnings (INFO level and above).
- `logs/error.log`: Captures system tracebacks, exceptions, database errors, and crashes (ERROR level).
- `logs/security.log`: Logs unauthorized endpoint hits, blocked IP queries, and access attempts (WARNING level).
- `logs/request.log`: Unified request-level duration logs for auditing server traffic.

---

### Module 5: Custom Error Templates & Views
Returns user-friendly, responsive error pages styling for:
- **403 Forbidden**: Access restricted or IP blocked.
- **404 Not Found**: Page or resource does not exist.
- **500 Internal Error**: Internal system failure.

---

### Module 6: Admin Panel Enhancements
Updates to `EmployeeAdmin` inside Django Admin:
- **Search fields**: Employee ID, first name, last name, email.
- **Filters**: Department, status, designation, joining date.
- **Readonly fields**: Forces the `employee_id` field to be read-only during updates, preventing ID modification after creation.
- **Date Hierarchy**: Enables navigation of records grouped by `joining_date`.
- **Bulk Actions**:
  - **Activate Selected**: Sets Employee status to active and flags corresponding User accounts `is_active=True`.
  - **Deactivate Selected**: Sets Employee status to inactive and flags corresponding User accounts `is_active=False`.
  - **Export CSV**: Generates and downloads a CSV export of selected employee database columns.
- **Blocked IP Manager**: Standardized admin CRUD for blocking and managing IP addresses.

---

### Module 7: HRMS Dashboard Analytics
Calculates metrics and updates `accounts/views.py` context to render:
- Headcount cards (Active/Inactive counts).
- Growth statistics (Registered Today/This Month).
- Visual horizontal progress bars illustrating Salary Distribution bands (Low: <$30k, Medium: $30k-$70k, High: >$70k).
- Table showing average salary and total salary budget per department.

---

## 2. Setup & Execution Instructions

### A. Run Database Migrations
Compile and apply database alterations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### B. Seed Sample Data
Populate the database tables with 10 departments, 20 managers, and 100 employee records:
```bash
python manage.py seed_data
```

### C. Run Management Commands
To generate summaries and reports:
```bash
python manage.py generate_reports
```
To check for inactive profiles and deactivate them:
```bash
python manage.py deactivate_inactive_users
```

### D. Verify Operations
1. **Server Start**: Start the server:
   ```bash
   python manage.py runserver
   ```
2. **Accessing the Portal**: Open http://127.0.0.1:8000/ and log in.
3. **Verify IP Blocking**: Add `127.0.0.1` to the `BlockedIP` list in Django Admin. Refreshing the dashboard should return the custom 403 Forbidden page.
4. **Log verification**: Check `logs/` directory files (`request.log`, `application.log`) to verify request and duration entries.
