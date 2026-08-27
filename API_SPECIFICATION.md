# 🚀 Genie-Powered Campus Intelligence — Shared API Specification & Team Contract

> **Single Source of Truth** for Backend and Frontend Developers (Team of 5).
> All team members **MUST** import endpoint paths and payload types from `shared/` (`endpoints.py` or `endpoints.ts`).

---

## 👥 5-Developer Role & Domain Responsibilities

| Dev | Assigned Role / Domain | Core Responsibilities & Assigned Routers |
| :--- | :--- | :--- |
| **Dev 1 (Lead)** | **Core, Auth & Databricks Genie Engine** | `auth.py`, `genie.py`, `shared/` schemas, Databricks Genie API connection |
| **Dev 2** | **Dean Dashboard & Operations Head** | `dean.py`, `ops_research.py` (Campus/Facility What-If, Budget, Transport) |
| **Dev 3** | **Students & Educators (HOD Dept)** | `students_educators.py` (Attendance, Timetable, Fees, Assignments, Results) |
| **Dev 4** | **Placement Teams & Admin Offices** | `placement_admin.py` (Placement Readiness, Recruiter Demand, Fee Mgmt, Admissions) |
| **Dev 5** | **Clubs & Researchers** | `clubs.py`, `ops_research.py` (Talent Radar, Event Predictor, Research Collision) |

---

## 🔐 Auth & Role-Based Access Control (RBAC)

### User Roles
- `STUDENT`
- `EDUCATOR`
- `DEAN`
- `HOD`
- `PLACEMENT_OFFICER`
- `ADMIN_OFFICER`
- `OPERATIONS_HEAD`
- `RESEARCHER`
- `CLUB_LEAD`

---

## 📡 Complete API Endpoint Table

### 1. Auth & Core Genie Engine (Dev 1)
| HTTP Method | Endpoint Path | Description | Access Role |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/auth/login` | Authenticate user & verify database credentials | Public |
| `GET` | `/api/v1/auth/me` | Get current logged-in user profile & role | Any Authenticated |
| `POST` | `/api/v1/genie/query` | Execute natural language query via Databricks Genie Agent | Any Authenticated |
| `GET` | `/api/v1/genie/history` | Retrieve user's previous Genie interactions | Any Authenticated |

### 2. Dean Dashboard (Dev 2)
| HTTP Method | Endpoint Path | Description | Access Role |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/dean/calendar-events` | Campus academic & event calendar | `DEAN`, `HOD` |
| `GET` | `/api/v1/dean/leaderboard` | Academic & department performance leaderboard | `DEAN`, `HOD` |
| `GET` | `/api/v1/dean/placement-analysis` | High-level placement statistics & metrics | `DEAN`, `HOD` |
| `GET` | `/api/v1/dean/campus-intelligence` | Aggregated campus metrics & AI insights | `DEAN` |
| `POST` | `/api/v1/dean/what-if-simulator` | Simulate budget/resource/enrollment policy changes | `DEAN` |
| `GET` | `/api/v1/dean/hidden-problems` | AI-detected operational & academic bottlenecks | `DEAN` |
| `POST` | `/api/v1/dean/budget-optimizer` | Optimize department budget allocation | `DEAN` |
| `GET` | `/api/v1/dean/opportunity-equity` | Resource distribution & equity metrics | `DEAN` |

### 3. Students & Educators — HOD Dept (Dev 3)
| HTTP Method | Endpoint Path | Description | Access Role |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/students/attendance` | View student attendance records | `STUDENT`, `EDUCATOR`, `HOD` |
| `GET` | `/api/v1/students/announcements` | Campus & department notices | All Roles |
| `GET` | `/api/v1/students/fees` | Student fee status & breakdown | `STUDENT`, `ADMIN_OFFICER` |
| `GET` | `/api/v1/students/assignments` | View & submit course assignments | `STUDENT`, `EDUCATOR` |
| `GET` | `/api/v1/students/results` | Academic results & GPA summary | `STUDENT`, `EDUCATOR`, `HOD` |
| `GET` | `/api/v1/educators/workload` | Faculty teaching workload analysis | `EDUCATOR`, `HOD` |
| `GET` | `/api/v1/educators/timetable` | Class timetable & schedule | `EDUCATOR`, `STUDENT` |
| `GET` | `/api/v1/educators/collaboration-finder`| Find cross-department educators for research | `EDUCATOR`, `HOD` |
| `POST` | `/api/v1/educators/assessments` | Publish grades and feedback | `EDUCATOR`, `HOD` |

### 4. Placement Teams & Admin Offices (Dev 4)
| HTTP Method | Endpoint Path | Description | Access Role |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/placement/student-performance` | Student eligibility & skill profile | `PLACEMENT_OFFICER`, `DEAN` |
| `GET` | `/api/v1/placement/partnered-companies` | Corporate partners & recruiter directory | `PLACEMENT_OFFICER` |
| `GET` | `/api/v1/placement/calendar` | Drive dates & interview schedules | All Roles |
| `GET` | `/api/v1/placement/readiness-predictor` | AI-predicted placement readiness score | `PLACEMENT_OFFICER`, `STUDENT` |
| `POST` | `/api/v1/placement/intervention-optimizer`| Interventions for at-risk students | `PLACEMENT_OFFICER` |
| `GET` | `/api/v1/placement/recruiter-demand-radar`| Industry skill demand forecast | `PLACEMENT_OFFICER`, `DEAN` |
| `POST` | `/api/v1/admin/fees-management` | Fee structure configuration & status | `ADMIN_OFFICER` |
| `POST` | `/api/v1/admin/admissions` | Manage admissions & student registrations | `ADMIN_OFFICER` |
| `GET` | `/api/v1/admin/bank-statements` | Financial statement & audit tracking | `ADMIN_OFFICER` |
| `POST` | `/api/v1/admin/transport-allocation` | Bus route & seat management | `ADMIN_OFFICER`, `OPERATIONS_HEAD` |

### 5. Clubs & Researchers (Dev 5)
| HTTP Method | Endpoint Path | Description | Access Role |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/clubs/hidden-talent-radar` | AI-driven student skill & talent finder | `CLUB_LEAD`, `EDUCATOR` |
| `POST` | `/api/v1/clubs/collaboration-genie` | Cross-club collaboration suggestions | `CLUB_LEAD` |
| `POST` | `/api/v1/clubs/event-success-predictor` | Predict event attendance & engagement | `CLUB_LEAD` |
| `GET` | `/api/v1/clubs/smart-event-timing` | Optimal clash-free event slot generator | `CLUB_LEAD` |
| `GET` | `/api/v1/clubs/future-leader-finder` | Identify potential club leadership candidates | `CLUB_LEAD`, `HOD` |
| `GET` | `/api/v1/researchers/collision-detector` | Detect duplicate or overlapping research work | `RESEARCHER`, `HOD` |
| `POST` | `/api/v1/researchers/team-builder` | AI research team builder by skill matrix | `RESEARCHER` |
| `GET` | `/api/v1/researchers/opportunity-radar` | Grants & publication opportunity finder | `RESEARCHER` |
| `GET` | `/api/v1/researchers/unused-asset-finder` | Lab equipment & computing resource availability | `RESEARCHER`, `OPERATIONS_HEAD` |

### 6. Operations Head (Dev 2 / Dev 5)
| HTTP Method | Endpoint Path | Description | Access Role |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/operations/demand-prediction` | Campus facility & energy demand prediction | `OPERATIONS_HEAD` |
| `GET` | `/api/v1/operations/resource-utilization` | Lab/classroom utilization metrics | `OPERATIONS_HEAD` |
| `POST` | `/api/v1/operations/facility-what-if` | Facility allocation simulator | `OPERATIONS_HEAD` |
| `GET` | `/api/v1/operations/maintenance-radar` | Predictive maintenance alerts | `OPERATIONS_HEAD` |
| `GET` | `/api/v1/operations/campus-flow` | Student foot-traffic & flow analysis | `OPERATIONS_HEAD` |

---

## ⚡ Databricks Genie Integration Standard Payload

All Genie-backed features invoke `POST /api/v1/genie/query` with:

```json
{
  "prompt": "Show top 5 departments with the highest placement readiness gap",
  "context_domain": "PLACEMENT",
  "filters": {
    "academic_year": "2025-2026",
    "department_id": "CSE"
  }
}
```

**Response Format**:
```json
{
  "status": "success",
  "query_id": "genie_q_987123",
  "natural_answer": "Computer Science has a 12% gap in Cloud Engineering skills compared to industry demand.",
  "sql_generated": "SELECT department, readiness_score FROM placement_analytics WHERE gap > 0.10 ORDER BY gap DESC LIMIT 5",
  "structured_data": [
    { "department": "CSE", "gap_percentage": 12.5, "recommended_action": "Conduct AWS/Azure workshop" }
  ],
  "visualization_suggestion": "BAR_CHART"
}
```
