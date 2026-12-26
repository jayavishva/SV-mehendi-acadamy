# SV Mehendi Mixology & Academy — Django + MySQL

A starter LMS with public course pages, student accounts, manual UPI payment submission, staff payment review, lifetime enrollments, lesson progress, and server-side video access checks.

## Requirements
- Python 3.10+
- MySQL 8.0
- A compiler/build tools for `mysqlclient` if a wheel is unavailable
- PHP is not required

## 1. Create database
In MySQL Workbench or MySQL CLI:

```sql
CREATE DATABASE sv_mehendi_academy CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 2. Install and configure
Windows PowerShell:

```powershell
cd sv_mehendi_academy
py -m venv venv
.\venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env`: set a long random `SECRET_KEY`, MySQL credentials, `UPI_ID`, and `UPI_NAME`.

If `mysqlclient` fails to install on Windows, install the matching Microsoft C++ Build Tools or use a compatible prebuilt wheel. Do not silently switch production to SQLite; this project is configured for MySQL.

## 3. Run migrations and create admin accounts

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Create additional admins through `/django-admin/auth/user/add/`. Set **Staff status** for trusted administrators. Only superusers should grant staff access. Multiple staff accounts are supported.

URLs:
- Public site: http://127.0.0.1:8000/
- Course catalogue: http://127.0.0.1:8000/courses/
- Student registration: http://127.0.0.1:8000/accounts/register/
- Student login: http://127.0.0.1:8000/accounts/login/
- Student dashboard: http://127.0.0.1:8000/student/
- Admin dashboard: http://127.0.0.1:8000/manage/
- Django admin: http://127.0.0.1:8000/django-admin/

## 4. Add courses and lessons
Login to Django admin, create courses (Beginner / Advanced), then add lessons. Upload lesson videos. Keep lessons unpublished until the video has been tested. Add course title, slug, price, duration, description and active status.

## 5. Payment workflow
1. Student chooses a course and pays to the configured UPI ID.
2. Student submits UTR/reference and screenshot.
3. Payment stays pending.
4. Staff checks the actual UPI/bank statement and recipient, amount, date and UTR.
5. Staff approves or rejects in `/manage/payments/`.
6. Approval creates an active lifetime enrollment. Student can then watch course lessons.

A screenshot is not proof of settlement. Do not approve based on an image alone. This is manual UPI verification; no automatic bank reconciliation or payment gateway webhook is included.

## 6. Private media and video security
`private_uploads/` is not mapped as a public static directory. Video requests pass through a Django view that checks login and active enrollment before opening the file. Payment screenshots are not served by a public URL in this starter. Payment screenshots can be opened through the staff-only `/manage/payment-proof/<id>/` endpoint; the endpoint checks staff access and does not publish the upload directory.

The Django `FileResponse` approach enforces authorization but is not DRM. A determined user can still capture playback. For production, store videos in a private object store/video platform and issue short-lived signed playback URLs after the same enrollment check. Configure web server protections and backups.

## 7. Production checklist — do not skip
- Set `DEBUG=False`, strong `SECRET_KEY`, real `ALLOWED_HOSTS`, HTTPS and secure cookies.
- Put `private_uploads` outside the web root and restrict filesystem access.
- Configure a private video provider with expiring signed playback.
- Add a staff-only proof image view (do not expose screenshot paths publicly).
- Add login throttling, email verification, audit logs, backups and monitoring.
- Use a real payment gateway with server-side signature/webhook verification if automatic confirmation is required.
- Review privacy policy, refund policy, course terms and local legal/tax obligations.
- Configure static collection and a production WSGI/ASGI server.

## Notes
- Lifetime access is represented by an enrollment with no expiry date.
- Multiple admins are Django staff accounts. Do not make every staff member a superuser.
- Course creation and lesson management are available through Django admin.
- This is a runnable development foundation, not a fully audited production deployment.


## SV Mehendi Academy flagship courses

The seed command creates or updates these two courses:

1. **Mehendi Mixology Masterclass** — ingredient selection, paste mixing, dye release, consistency testing, cone filling and storage.
2. **Beginner to Advanced Henna Artist** — basic strokes, motifs, Arabic patterns, mandalas, intricate compositions, bridal layouts and professional client handling.

After configuring MySQL and running migrations, run:

```bash
python manage.py seed_courses
```

The course catalogue and detail pages display each curriculum. To add prerecorded lessons, sign in to `/django-admin/`, open **Lessons**, choose the relevant course, enter the lesson title and order, upload the video file, and publish it. Upload one lesson video per lesson record. The current project stores uploaded files in its private upload directory; for production-scale video delivery, connect a private video host with signed playback URLs.


## Responsive design

The website includes responsive breakpoints for narrow phones (320px+), phones, tablets, laptops and wide desktop screens. The navigation collapses on smaller screens, course and content columns use Bootstrap's responsive grid, forms and buttons fit mobile widths, lesson videos scale to the viewport, and wide tables can scroll horizontally instead of breaking the page. Test the site in browser device emulation at 360px, 390px, 768px, 1024px and 1440px widths.
