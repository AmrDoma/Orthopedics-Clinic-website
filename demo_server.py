from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="OrthoConnect HCIS Demo Server")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/public", StaticFiles(directory=str(ROOT / "public")), name="public")

DEMO_BAR = """
<script>
try {
  if (!localStorage.getItem("token")) {
    localStorage.setItem("token", "orthoconnect-demo-token");
  }
} catch (e) {}
</script>
<div id="ortho-demo-switcher" style="position:fixed;bottom:14px;right:14px;z-index:99999;display:flex;gap:6px;flex-wrap:wrap;padding:8px 12px;background:#111827;color:#f9fafb;border:1px solid #374151;border-radius:10px;font-family:system-ui,sans-serif;font-size:12px;box-shadow:0 10px 25px rgba(0,0,0,0.25);align-items:center;">
  <span style="color:#9ca3af;font-weight:600;margin-right:4px;">OrthoConnect Demo:</span>
  <a href="/client/home.html" style="color:#f9fafb;text-decoration:none;padding:4px 8px;border-radius:6px;background:#1f2937;">Clinic Home</a>
  <a href="/client/Admin/admin.html" style="color:#f9fafb;text-decoration:none;padding:4px 8px;border-radius:6px;background:#1f2937;">Admin Analytics</a>
  <a href="/client/Doctor/doctor.html" style="color:#f9fafb;text-decoration:none;padding:4px 8px;border-radius:6px;background:#1f2937;">Doctor Portal</a>
  <a href="/client/patient/patient.html" style="color:#f9fafb;text-decoration:none;padding:4px 8px;border-radius:6px;background:#1f2937;">Patient Portal</a>
</div>
"""

APPOINTMENTS = [
    {
        "_id": "app-101",
        "id": "101",
        "name": "Nourhan El-Sayed",
        "patientName": "Nourhan El-Sayed",
        "patient_name": "Nourhan El-Sayed",
        "doctor": "Dr. Tarek Mansour",
        "doctorName": "Dr. Tarek Mansour",
        "doctor_name": "Dr. Tarek Mansour",
        "date": "2026-11-28",
        "time": "10:30",
        "status": "Confirmed",
        "type": "ACL Reconstruction Follow-up",
        "email": "nourhan@clinic.eg",
        "phone": "01012345678",
        "age": 27,
        "gender": "Female",
    },
    {
        "_id": "app-102",
        "id": "102",
        "name": "Karim Abdelrahman",
        "patientName": "Karim Abdelrahman",
        "patient_name": "Karim Abdelrahman",
        "doctor": "Dr. Hany Soliman",
        "doctorName": "Dr. Hany Soliman",
        "doctor_name": "Dr. Hany Soliman",
        "date": "2026-11-28",
        "time": "12:00",
        "status": "Paid",
        "type": "Shoulder Rotator Cuff MRI Review",
        "email": "karim@clinic.eg",
        "phone": "01123456789",
        "age": 34,
        "gender": "Male",
    },
    {
        "_id": "app-103",
        "id": "103",
        "name": "Salma Hassan",
        "patientName": "Salma Hassan",
        "patient_name": "Salma Hassan",
        "doctor": "Dr. Tarek Mansour",
        "doctorName": "Dr. Tarek Mansour",
        "doctor_name": "Dr. Tarek Mansour",
        "date": "2026-11-29",
        "time": "14:30",
        "status": "Pending",
        "type": "Lumbar Disc Consultation",
        "email": "salma@clinic.eg",
        "phone": "01234567890",
        "age": 41,
        "gender": "Female",
    },
]

DOCTORS = [
    {"_id": "dr-1", "name": "Dr. Tarek Mansour", "first_name": "Tarek", "last_name": "Mansour", "email": "tarek.mansour@orthoconnect.eg", "phone": "01099887766", "specialty": "Sports Orthopedics & Knee Surgery", "role": "doctor"},
    {"_id": "dr-2", "name": "Dr. Hany Soliman", "first_name": "Hany", "last_name": "Soliman", "email": "hany.soliman@orthoconnect.eg", "phone": "01055443322", "specialty": "Spine & Trauma Reconstruction", "role": "doctor"},
    {"_id": "dr-3", "name": "Dr. Mariam Nabil", "first_name": "Mariam", "last_name": "Nabil", "email": "mariam.nabil@orthoconnect.eg", "phone": "01288776655", "specialty": "Pediatric Orthopedics", "role": "doctor"},
]

PATIENTS = [
    {"_id": "pt-1", "name": "Nourhan El-Sayed", "first_name": "Nourhan", "last_name": "El-Sayed", "email": "nourhan@clinic.eg", "phone": "01012345678", "age": 27, "gender": "Female", "diagnosis": "Post-op ACL Week 6"},
    {"_id": "pt-2", "name": "Karim Abdelrahman", "first_name": "Karim", "last_name": "Abdelrahman", "email": "karim@clinic.eg", "phone": "01123456789", "age": 34, "gender": "Male", "diagnosis": "Supraspinatus Tendinopathy"},
    {"_id": "pt-3", "name": "Salma Hassan", "first_name": "Salma", "last_name": "Hassan", "email": "salma@clinic.eg", "phone": "01234567890", "age": 41, "gender": "Female", "diagnosis": "L4-L5 Disc Protrusion"},
]


@app.get("/")
def root_redirect():
    return RedirectResponse(url="/client/home.html")


@app.get("/check_token_validity")
@app.get("/check_token")
def check_token():
    return {"valid": True, "role": "admin", "status": "ok"}


@app.post("/login")
async def login(req: Request):
    body = await req.json()
    email = str(body.get("email", "")).lower()
    role = "doctor" if "dr" in email or "doctor" in email else ("admin" if "admin" in email else "patient")
    return {"access_token": "orthoconnect-demo-token", "token": "orthoconnect-demo-token", "role": role}


@app.get("/personal_data")
def personal_data():
    return {
        "_id": "usr-demo",
        "name": "Dr. Tarek Mansour",
        "first_name": "Tarek",
        "last_name": "Mansour",
        "email": "tarek.mansour@orthoconnect.eg",
        "phone": "+20 100 826 7676",
        "age": 38,
        "gender": "Male",
        "role": "doctor",
        "image": "/public/assets/images/cover-bg.jpg",
    }


@app.get("/Dashboard")
def dashboard():
    return {
        "Total": [{"patients": 284, "appointments": 642, "doctors": 12, "revenue": "194,500 EGP"}],
        "recent_appointments": APPOINTMENTS,
        "monthly": [38, 45, 52, 61, 58, 74, 82, 79, 88, 94, 102, 115],
    }


@app.get("/get_count_of_allapps")
def count_apps():
    return {"pending": 18, "completed": 142, "cancelled": 9}


@app.get("/get_appointments")
@app.get("/all_appointments")
@app.get("/get_today_appointments")
def get_appointments():
    return APPOINTMENTS


@app.get("/get_doctors")
def get_doctors():
    return DOCTORS


@app.get("/get_patients")
@app.get("/get_lifetime_doctor_patients")
def get_patients():
    return PATIENTS


@app.get("/get_patient_info")
@app.post("/get_patient_info")
def get_patient_info():
    return PATIENTS[0]


@app.api_route("/{subpath:path}", methods=["GET", "POST", "PATCH", "PUT", "DELETE"])
async def catch_all_client_or_api(subpath: str, request: Request):
    file_candidate = (ROOT / subpath).resolve()
    if str(file_candidate).startswith(str(ROOT)) and file_candidate.is_file():
        if file_candidate.suffix.lower() == ".html":
            html = file_candidate.read_text(encoding="utf-8", errors="ignore")
            if "</body" in html:
                idx = html.lower().rfind("</body")
                html = html[:idx] + DEMO_BAR + html[idx:]
            else:
                html = html + DEMO_BAR
            return HTMLResponse(content=html)
        return FileResponse(str(file_candidate))
    return JSONResponse({"status": "ok", "demo": True})
