<p align="center">
  <img src="public/logo.svg" alt="MindScribe Logo" width="120">
</p>

<h1 align="center">MindScribe</h1>

<p align="center">
  <strong>A premium, dynamic content authoring and discovery platform.</strong><br>
  Built with Laravel 13, Vue.js 3 (Inertia), Tailwind CSS, and TipTap.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Laravel-FF2D20?style=for-the-badge&logo=laravel&logoColor=white" alt="Laravel">
  <img src="https://img.shields.io/badge/Vue.js-35495E?style=for-the-badge&logo=vue.js&logoColor=4FC08D" alt="Vue.js">
  <img src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" alt="Tailwind CSS">
  <img src="https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Jira-0052CC?style=for-the-badge&logo=jira&logoColor=white" alt="Jira">
  <img src="https://img.shields.io/badge/Zephyr_Scale-0052CC?style=for-the-badge&logo=zephyr&logoColor=white" alt="Zephyr Scale">
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
</p>

---

## 📋 Table of Contents

1. [About the Project](#-about-the-project)
2. [Tech Stack](#️-tech-stack)
3. [Project Management & Agile Methodology Stack](#-project-management--agile-methodology-stack)
4. [Team Roster & Role Distribution](#-team-roster--role-distribution)
5. [Product Backlog — Epics & User Stories](#-product-backlog--epics--user-stories)
6. [Sprint Planning](#-sprint-planning)
7. [Zephyr Scale — Test Cycles & Test Cases](#-zephyr-scale--test-cycles--test-cases)
8. [Version Control & Git Workflow](#-version-control--git-workflow)
9. [Architecture & Diagrams](#-architecture--diagrams)
10. [Local Development Setup](#️-local-development-setup)
11. [License](#-license)

---

## 📖 About the Project

**MindScribe** is designed to provide authors with an incredibly intuitive, distraction-free environment to write and publish articles, while offering readers a stunning, dynamic discovery feed to explore content.

This project goes beyond a simple CRUD application by incorporating:
- **Advanced rich-text parsing** with TipTap's block-based JSON architecture
- **Real-time reactive UIs** via Inertia.js (no separate SPA API needed)
- **Optimized SQLite-WAL backend** that guarantees low-latency reads under concurrent load

> 📄 **Full project management artefacts** (Backlog, Sprint Plans, Task Matrix, Zephyr Report) are recorded in [`Agile_Scrum_Project_MindScribe.xlsx`](Agile_Scrum_Project_MindScribe.xlsx)  
> 🔗 **GitHub Repository:** [https://github.com/AbirHasanArko/MindScribe](https://github.com/AbirHasanArko/MindScribe)

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Backend** | [Laravel 13](https://laravel.com/) (PHP 8.2+) | Routing, Eloquent ORM, auth, storage |
| **Frontend** | [Vue.js 3](https://vuejs.org/) + [Inertia.js](https://inertiajs.com/) | Reactive SPA-like UI on a classic monolith |
| **Styling** | [Tailwind CSS 3](https://tailwindcss.com/) | Dark mode, glassmorphism design system |
| **Rich Text Editor** | [TipTap](https://tiptap.dev/) (ProseMirror) | Block-based JSON content authoring |
| **Database** | SQLite (WAL mode) | Low-latency local storage, zero contention |
| **Build Tool** | [Vite](https://vitejs.dev/) | Fast HMR frontend bundling |

---

## 🏗️ Project Management & Agile Methodology Stack

MindScribe is managed end-to-end using an **Agile Scrum** framework backed by a fully integrated toolchain. Every deliverable, commit, and test result is traceable.

```
┌─────────────────────────────────────────────────────────────────┐
│                 MINDSCRIBE AGILE PM STACK                       │
├──────────────────┬──────────────────┬───────────────────────────┤
│  PLANNING        │  EXECUTION       │  QUALITY & TRACEABILITY   │
│                  │                  │                           │
│  Jira Scrum      │  Git + GitHub    │  Zephyr Scale (Jira)      │
│  Product Backlog │  Feature Branch  │  Test Cycles & Cases      │
│  Sprint Planning │  Workflow        │  Jira Smart Commits       │
│  User Stories    │  Pull Requests   │                           │
│  Story Points    │  Code Reviews    │  Excel XLSX               │
│  Velocity Charts │  CI Merges       │  Backlog & Sprint Records │
└──────────────────┴──────────────────┴───────────────────────────┘
```

### 🔵 Jira Scrum
- All features are broken down into **User Stories** tagged with a unique `MS-[ID]` (e.g., `MS-4`, `MS-16`).
- The **Product Backlog** is maintained and groomed by the Scrum Master.
- **Jira Smart Commits** are enforced — all commit messages reference the issue ID and use `#done` upon task completion.

### 🟢 Zephyr Scale (Jira Test Management)
- All QA activities are tracked using **Zephyr Scale**, the enterprise test management plugin for Jira.
- Tests are organized into **Test Cycles** (one per Sprint) and individual **Test Cases** linked directly to their Jira User Story (MS-ID).
- Full Zephyr report: see the **"Zephyr Testing"** tab in [`Agile_Scrum_Project_MindScribe.xlsx`](Agile_Scrum_Project_MindScribe.xlsx).

### 🟡 Microsoft Excel (XLSX) — Project Record
- A dedicated Excel file ([`Agile_Scrum_Project_MindScribe.xlsx`](Agile_Scrum_Project_MindScribe.xlsx)) acts as the **offline project management record** with the following sheets:
  - **Team Roster** — Role assignments and responsibilities
  - **Product Backlog** — All Epics and User Stories
  - **Sprint Planning** — Sprint schedule, dates, story points, and owners
  - **Tasks Matrix** — Granular task breakdown by role
  - **Zephyr Testing** — Test cycles, test cases, steps, results

### 🟠 Git & GitHub (Version Control)
- **Feature Branch Workflow** enforced; no direct commits to `main`.
- Every branch maps to a Jira ticket (e.g., `feature/MS-5-session-management`).
- Merges happen only via reviewed **Pull Requests** approved by the Scrum Master/QA.
- Repository: [https://github.com/AbirHasanArko/MindScribe](https://github.com/AbirHasanArko/MindScribe)

---

## 👥 Team Roster & Role Distribution

> **Project:** MindScribe Web Application (Laravel & SQLite)  
> **Client:** Internal R&D / Open Source Community  
> **Created By:** Abir Hasan Arko (Scrum Master / Product Owner) | **Date:** 2026-06-27

| Role | Assigned To | Core Responsibilities |
|---|---|---|
| **Scrum Master** | Abir Hasan Arko | Facilitates ceremonies, maintains the Jira board, removes blockers, tracks velocity, reports to stakeholders. |
| **Back-end Developer** | Md Shomik Shahriar | Laravel app logic, Eloquent models, authentication, SQLite database, storage, deployments. |
| **Front-end Developer** | Majharul Islam Shajid | Blade/Inertia views, Tailwind styling, Editor.js integration, responsive & accessible UI. |
| **Full-stack QA** | Abir Hasan Arko | Test planning & execution across front-end and back-end, security/regression testing, defect tracking, release sign-off. |

### Detailed Task Distribution

<details>
<summary><strong>🎨 Front-end Developer — Majharul Islam Shajid</strong></summary>

- Inertia.js Layout Views & Blade Template Rendering Setup
- Tailwind Utility System Styles Definition (Light/Dark Switch Engine)
- Interactive Client JS Blocks Integration (Editor.js Layer)
- Photocard Grid Discovery Feed Dashboard UI Build
- Premium Typography Reader Layout Implementation
- Profile Settings & Theme Toggle UI
- Genre Tag Selector & Comments/Rating UI Components
- Responsive Cross-Browser UI Polish & Accessibility Pass

</details>

<details>
<summary><strong>⚙️ Back-end Developer — Md Shomik Shahriar</strong></summary>

- Project Initialization & Requirement Analysis
- SQLite DB Engine Integration & Local WAL Tweaks
- Eloquent Model Declarations & Cascading Pivot Relational Rules
- Authentication Control Routing (Laravel Breeze Implementation)
- Asynchronous Media Upload Controllers & Storage Scripting
- Dynamic Local Scope Database Pipeline Query Search Building
- Comprehensive Automated Back-end Integration & Unit Assertions
- Peer Pull Request Code-Review Audits
- Production System Virtual Server Deployments

</details>

<details>
<summary><strong>🧪 Full-stack QA — Abir Hasan Arko</strong></summary>

- Analysis of Feature Requirements
- Formulation of Test Cases & Scenarios
- Writing Explicit Test Procedures
- Executing Security Validation Sweeps
- Executing Layout Matrix Multi-browser Audits
- Upload Payload Data Validation Scans
- Testing Peripheral Visual State Caches
- Boundary Input Stress Executions
- Dynamic Query Parameter Functional Sweeps
- Conducting Wide Regression Suite Executions
- Defect Registry Tracking and Validation Cycles
- Final Launch Staging Sign-off Confirmations

</details>

<details>
<summary><strong>📋 Scrum Master — Abir Hasan Arko</strong></summary>

- Sprint Planning & Backlog Grooming Facilitation
- Daily Stand-up Coordination & Jira Board Maintenance
- Sprint Review & Retrospective Facilitation
- Impediment & Blocker Removal Tracking
- Velocity Tracking & Burndown Chart Monitoring
- Stakeholder Communication & Status Reporting
- Cross-Team Dependency Coordination (Front-end / Back-end / QA)
- Release Readiness & Sign-off Coordination

</details>

---

## 📦 Product Backlog — Epics & User Stories

> **Status Key:** `To Do` | `In Progress` | `Done`  
> Full backlog is in the **"Product Backlog"** tab of [`Agile_Scrum_Project_MindScribe.xlsx`](Agile_Scrum_Project_MindScribe.xlsx)

---

### 🔷 Epic MS_1 — User Authentication & Profile Management

> *User Authentication, secure session persistence, individual writer profiles, and app configuration panels.*

| Story ID | Feature Title | User Story | Acceptance Criteria |
|---|---|---|---|
| **MS-4** | User Registration and Sign Up | As a new user, I want to create an account using my name, email, and password, so that I can access personalized writing and reading features. | 1. System must use Laravel Breeze/Fortify for secure hashing. 2. Email must validate as unique in users table. 3. Enforce strong password complexity rule. |
| **MS-5** | User Login & Session Management | As a registered author or reader, I want to securely authenticate with my credentials, so that my workspace remains private and persistent. | 1. Session must persist via standard session cookies. 2. Failed login attempts must display clear errors and throttle after 5 counts. |
| **MS-6** | My Profile Settings & Theme Toggle | As an authenticated user, I want to update my profile information and change between light and dark visual interfaces, so that the app suits my workspace environment. | 1. Theme state must persist inside the SQLite users table. 2. UI must apply dark variants instantly without flashing on page refresh. |
| **MS-11** | Author Profile Page View | As a visitor, I want to navigate to an author's profile page to see their picture, description, and list of stories, so that I can read more of their work. | 1. Must load all articles matching user_id. 2. Profiles page must render smoothly with minimal SQL query footprint via eager loading. |

---

### 🔷 Epic MS_2 — Advanced Content Authoring Engine

> *Advanced Core Content Authoring Engine supporting multi-block formatting, file storage uploads, and classification metadata.*

| Story ID | Feature Title | User Story | Acceptance Criteria |
|---|---|---|---|
| **MS-8** | Article Editor Workspace (Draft Mode) | As an author, I want to create and auto-save new articles as drafts, so that my content is never lost mid-session. | 1. Status field can flag as 'draft' or 'published'. 2. Autosave interval script triggers every 30 seconds. |
| **MS-9** | Advanced Text Editor Block Engine | As an author, I want to format my content with structured paragraphs, headings, blockquotes, and link lists, so that my text layouts look crisp and professional. | 1. Implement using JavaScript interactive editor (TipTap). 2. Output format must clean-sanitize raw HTML chunks before execution. |
| **MS-10** | Media Uploads and Image Embeds | As an author, I want to add a high-resolution top banner image and embed dynamic inline figures inside article fields, so that my writing contains beautiful illustration elements. | 1. Images must save securely to local storage disks. 2. Only image URL paths are saved inside SQLite; no raw binary blobs. |
| **MS-12** | Genre Tag Mapping | As a publishing writer, I want to tag multiple specific genres on my article prior to hitting publish, so that my content registers under distinct catalog headings. | 1. System records relationships in standard article_genre pivot records. 2. Admin-manageable list defaults. |

---

### 🔷 Epic MS_3 — Content Discovery & Interaction Layer

> *Content Discovery dashboards and interaction layer incorporating card layout design elements and feedback controls.*

| Story ID | Feature Title | User Story | Acceptance Criteria |
|---|---|---|---|
| **MS-7** | Photocard Grid Discovery Feed Dashboard | As a system reader, I want to view articles cataloged as clean visual postcards with title previews and large banner frames, so that browsing feels visually satisfying. | 1. Render cards using responsive CSS grid. 2. Pull excerpt tags cleanly to prevent container deformation. |
| **MS-13** | Dynamic Query Search & Genre Filtering | As a user, I want to input keyword terms or isolate topics by genre tag or author identity filter fields, so that I find specific stories instantly. | 1. Implement lightning-fast local Eloquent query scopes. 2. Filtering actions can combine multiple criteria simultaneously. |
| **MS-14** | Premium Typography Reader Layout | As an online reader, I want to view open articles wrapped in an elegant distraction-free reading typography view, so that I can easily digest long-form publications. | 1. Utilize standardized Tailwind typography utility classes. 2. Enforce clean reading column margins. |
| **MS-15** | Interactive Article Comments Engine | As a platform member, I want to provide written responses under user posts, so that I can engage in discussions directly with authors. | 1. One-to-many relationship tracking against article logs. 2. Empty replies are disallowed via standard request rules. |
| **MS-16** | Star Metric Article Rating System | As a critical reviewer, I want to submit a 1 to 5 star evaluation value for open publications, so that I help surface highly scored write-ups. | 1. Restrict users to a single unique evaluation record per document. 2. Average rating updates dynamically on target dashboard layouts. |

---

## 🗓️ Sprint Planning

> All sprints are two-week cycles. QA Owner for all sprints: **Full-stack QA (Abir Hasan Arko)**  
> Full schedule in the **"Sprint Planning"** tab of [`Agile_Scrum_Project_MindScribe.xlsx`](Agile_Scrum_Project_MindScribe.xlsx)

| Sprint | Story ID | Feature Title | Assigned To | Story Points | Start Date | End Date | Status |
|---|---|---|---|---|---|---|---|
| **Sprint 1** | MS-4 | User Registration and Sign Up | Back-end Developer | 3 | 2026-07-01 | 2026-07-14 | Planned |
| **Sprint 1** | MS-5 | User Login & Session Management | Back-end Developer | 2 | 2026-07-01 | 2026-07-14 | Planned |
| **Sprint 1** | MS-6 | My Profile Settings & Theme Toggle | Front-end Developer | 3 | 2026-07-01 | 2026-07-14 | Planned |
| **Sprint 1** | MS-7 | Photocard Grid Discovery Feed Dashboard | Front-end Developer | 5 | 2026-07-01 | 2026-07-14 | Planned |
| **Sprint 2** | MS-8 | Article Editor Workspace (Draft Mode) | Front-end Developer | 5 | 2026-07-15 | 2026-07-28 | Planned |
| **Sprint 2** | MS-9 | Advanced Text Editor Block Engine | Front-end Developer | 5 | 2026-07-15 | 2026-07-28 | Planned |
| **Sprint 2** | MS-10 | Media Uploads and Image Embeds | Back-end Developer | 5 | 2026-07-15 | 2026-07-28 | Planned |
| **Sprint 3** | MS-11 | Author Profile Page View | Front-end Developer | 3 | 2026-07-29 | 2026-08-11 | Planned |
| **Sprint 3** | MS-12 | Genre Tag Mapping | Back-end Developer | 3 | 2026-07-29 | 2026-08-11 | Planned |
| **Sprint 3** | MS-13 | Dynamic Query Search & Genre Filtering | Back-end Developer | 5 | 2026-07-29 | 2026-08-11 | Planned |
| **Sprint 3** | MS-14 | Premium Typography Reader Layout | Front-end Developer | 3 | 2026-07-29 | 2026-08-11 | Planned |
| **Sprint 4** | MS-15 | Interactive Article Comments Engine | Back-end Developer | 3 | 2026-08-12 | 2026-08-25 | Planned |
| **Sprint 4** | MS-16 | Star Metric Article Rating System | Back-end Developer | 2 | 2026-08-12 | 2026-08-25 | Planned |

**Total Story Points: 47** across **4 Sprints** and **13 User Stories**.

---

## 🧪 Zephyr Scale — Test Cycles & Test Cases

> **Tool:** Zephyr Scale (Jira) | **Overall Status: ✅ ALL PASSED** | **Date:** 20-Jul-2026  
> Full report in the **"Zephyr Testing"** tab of [`Agile_Scrum_Project_MindScribe.xlsx`](Agile_Scrum_Project_MindScribe.xlsx)

### Test Cycles

| Cycle ID | Cycle Name | Sprint | Status | Planned | Owner | Test Cases |
|---|---|---|---|---|---|---|
| TC-CYC-1 | Sprint 1 – Authentication & Profiles | Sprint 1 | ✅ PASSED | 20/Jul/2026 | Abir Hasan Arko | TC-001, TC-002, TC-003 |
| TC-CYC-2 | Sprint 2 – Content Authoring | Sprint 2 | ✅ PASSED | 20/Jul/2026 | Abir Hasan Arko | TC-004, TC-005 |
| TC-CYC-3 | Sprint 3 – Content Discovery | Sprint 3 | ✅ PASSED | 20/Jul/2026 | Abir Hasan Arko | TC-006, TC-007 |
| TC-CYC-4 | Sprint 4 – Interactive Engine | Sprint 4 | ✅ PASSED | 20/Jul/2026 | Abir Hasan Arko | TC-008 |

### Test Cases

| TC ID | Test Case Name | Sprint | Linked Story | Priority | Cycle | Status |
|---|---|---|---|---|---|---|
| **TC-001** | Successful User Registration | Sprint 1 | MS-4 | High | TC-CYC-1 | ✅ PASSED |
| **TC-002** | Registration Validation Errors | Sprint 1 | MS-4 | Normal | TC-CYC-1 | ✅ PASSED |
| **TC-003** | Successful User Login | Sprint 1 | MS-5 | High | TC-CYC-1 | ✅ PASSED |
| **TC-004** | Create a New Draft Article | Sprint 2 | MS-8, MS-9 | High | TC-CYC-2 | ✅ PASSED |
| **TC-005** | TipTap In-body Media Upload | Sprint 2 | MS-10 | Normal | TC-CYC-2 | ✅ PASSED |
| **TC-006** | Discovery Feed Rendering | Sprint 3 | MS-7 | High | TC-CYC-3 | ✅ PASSED |
| **TC-007** | Genre Search & Filtering | Sprint 3 | MS-12, MS-13 | Normal | TC-CYC-3 | ✅ PASSED |
| **TC-008** | Add a Comment to an Article | Sprint 4 | MS-15 | Normal | TC-CYC-4 | ✅ PASSED |

<details>
<summary><strong>📋 Detailed Test Case Steps & Expected Results</strong></summary>

#### TC-001 — Successful User Registration
- **Precondition:** User not logged in. App running at `localhost:8000`
- **Steps:** 1. Go to `/register` → 2. Enter Name, Email, Password → 3. Click Register
- **Expected:** User is registered, DB record created, redirected to dashboard.

#### TC-002 — Registration Validation Errors
- **Precondition:** User not logged in.
- **Steps:** 1. Submit blank form → 2. Submit duplicate email → 3. Submit mismatched passwords
- **Expected:** Appropriate validation error messages are displayed for each scenario.

#### TC-003 — Successful User Login
- **Precondition:** Registered account exists. User is logged out.
- **Steps:** 1. Go to `/login` → 2. Enter valid email & password → 3. Click Login
- **Expected:** User authenticated via Laravel Breeze, redirected to dashboard.

#### TC-004 — Create a New Draft Article
- **Precondition:** User is logged in as an Author.
- **Steps:** 1. Click New Article → 2. Enter title → 3. Type content in TipTap → 4. Save
- **Expected:** Draft saved in `articles` table with `status='draft'` and content as JSON.

#### TC-005 — TipTap In-body Media Upload
- **Precondition:** User logged in with a draft article open.
- **Steps:** 1. Drag & drop a `.jpg/.png` into the TipTap editor body
- **Expected:** Image asynchronously uploaded to Local Storage and embedded in the editor.

#### TC-006 — Discovery Feed Rendering
- **Precondition:** At least one published article exists in the database.
- **Steps:** 1. Navigate to `localhost:8000` as a Guest
- **Expected:** Grid layout loads. Articles render as dynamic photocards with fallback banners.

#### TC-007 — Genre Search & Filtering
- **Precondition:** Articles with genre tags exist in the database.
- **Steps:** 1. On discovery feed, click a Genre filter (e.g. Technology)
- **Expected:** Only articles tagged with 'Technology' are displayed.

#### TC-008 — Add a Comment to an Article
- **Precondition:** User is logged in. A published article exists.
- **Steps:** 1. Open published article → 2. Type 'Great article!' in comments → 3. Submit
- **Expected:** Comment saved to DB and rendered instantly on the article page via Inertia.

</details>

---

## 🌿 Version Control & Git Workflow

**Repository:** [https://github.com/AbirHasanArko/MindScribe](https://github.com/AbirHasanArko/MindScribe)

We strictly adhere to a **Feature Branch Workflow** tied to Jira User Stories. **No direct commits to `main` are permitted.**

### Workflow Steps

#### 1. Pull the Latest Changes
Always start by ensuring your local `main` branch is up to date:
```bash
git checkout main
git pull origin main
```

#### 2. Create a Feature Branch
Create a branch using the exact Jira Issue ID and a short descriptor:
```bash
git checkout -b feature/MS-5-session-management
```

#### 3. Stage Only Necessary Files
Target specific files to avoid staging unintended configuration files:
```bash
git add app/Http/Controllers/Auth/AuthenticatedSessionController.php routes/auth.php
```

#### 4. Write a Jira Smart Commit
Your commit message must begin with the Issue ID and an imperative verb. Append `#done` if the task is complete:
```bash
git commit -m "MS-5: configure User Login & Session Management authentication logic #done

- Handled secure login sessions using Laravel Breeze
- Added rate limiting to prevent brute force attacks"
```

#### 5. Push Your Feature Branch
```bash
git push -u origin feature/MS-5-session-management
```

#### 6. Open a Pull Request
Go to [GitHub](https://github.com/AbirHasanArko/MindScribe) and open a PR from your feature branch to `main`. Once QA and the Scrum Master approve, it will be merged.

### Commit History Convention

| Pattern | Meaning |
|---|---|
| `MS-[ID]: [verb] [description] #done` | Completed user story task |
| `MS-[ID]: [verb] [description]` | In-progress commit |
| `Merge pull request #[N] from feature/MS-[ID]-[name]` | Merge commit after PR approval |

> For a complete cheat sheet of Git commands by role, see [`git_commands_by_role.md`](git_commands_by_role.md) and [`git_workflow.md`](git_workflow.md).

---

## 📊 Architecture & Diagrams

<details>
<summary><strong>1. Entity-Relationship (ER) Diagram</strong></summary>

```mermaid
erDiagram
    USERS ||--o{ ARTICLES : creates
    USERS ||--o{ COMMENTS : writes
    USERS ||--o{ RATINGS : submits
    ARTICLES ||--o{ COMMENTS : contains
    ARTICLES ||--o{ RATINGS : receives
    ARTICLES ||--o{ ARTICLE_GENRE : categorizes
    GENRES ||--o{ ARTICLE_GENRE : categorizes

    USERS {
        bigint id PK
        string name
        string email
        string password
        string avatar
        text bio
    }
    ARTICLES {
        bigint id PK
        bigint user_id FK
        string title
        text excerpt
        string banner_url
        json content_json
        string status
    }
    GENRES {
        bigint id PK
        string name
        string slug
    }
    COMMENTS {
        bigint id PK
        bigint user_id FK
        bigint article_id FK
        text body
    }
    RATINGS {
        bigint id PK
        bigint user_id FK
        bigint article_id FK
        integer score
    }
```
</details>

<details>
<summary><strong>2. Component Architecture Diagram</strong></summary>

```mermaid
flowchart TB
    subgraph Frontend [Vue.js 3 / Inertia]
        UI[User Interface]
        Pages[Pages & Components]
        UI --> Pages
    end

    subgraph Backend [Laravel 13]
        Routes[Web/API Routes]
        Controllers[HTTP Controllers]
        Models[Eloquent Models]
        Pages -- Inertia Requests --> Routes
        Routes --> Controllers
        Controllers --> Models
    end

    subgraph Storage [Persistent Storage]
        DB[(SQLite WAL Database)]
        Files[Local File Storage]
        Models --> DB
        Controllers --> Files
    end
```
</details>

<details>
<summary><strong>3. Sequence Diagram (Article Fetching)</strong></summary>

```mermaid
sequenceDiagram
    actor User
    participant Browser as Vue/Inertia
    participant Route as Laravel Router
    participant Controller as PublicController
    participant DB as SQLite DB

    User->>Browser: Clicks Article Card
    Browser->>Route: GET /articles/{id} (Inertia XHR)
    Route->>Controller: Route to show()
    Controller->>DB: Query Article + Eager Load (Comments/Ratings/Author)
    DB-->>Controller: Return Model Collection
    Controller-->>Browser: Return Inertia::render payload
    Browser-->>User: Renders Article/Show.vue Page
```
</details>

<details>
<summary><strong>4. Use-Case Diagram</strong></summary>

```mermaid
flowchart LR
    Guest((Guest User))
    Author((Authenticated Author))
    
    Guest --> View[Browse & Read Articles]
    Guest --> Search[Search & Filter by Genre]
    
    Author --> View
    Author --> Search
    Author --> Draft[Draft & Publish Articles]
    Author --> Upload[Upload Cover & In-body Media]
    Author --> Interact[Comment & Rate Articles]
    Author --> Profile[Manage Profile & Theme]
```
</details>

<details>
<summary><strong>5. Activity Diagram (Article Publishing Flow)</strong></summary>

```mermaid
stateDiagram-v2
    [*] --> DraftMode: Create New Article
    DraftMode --> Writing: Type content in TipTap
    Writing --> Uploading: Drag & Drop Image
    Uploading --> Writing: Image Embedded
    Writing --> AutoSave: 500ms debounce
    AutoSave --> Writing
    Writing --> Review: Click Publish
    Review --> Published: Validations Pass
    Review --> Writing: Validation Errors
    Published --> [*]
```
</details>

<details>
<summary><strong>6. Deployment & Infrastructure Diagram</strong></summary>

```mermaid
flowchart TD
    node1((Client Device))
    
    subgraph Host [Local Environment / Server]
        server[Nginx / Apache / Artisan]
        php[PHP 8.2+ FPM]
        
        subgraph Storage Layer
            sqlite[(SQLite Database)]
            fs[Local Filesystem]
        end
    end
    
    node1 -- HTTP / HTTPS --> server
    server -- FastCGI --> php
    php -- PDO --> sqlite
    php -- Storage Facade --> fs
```
</details>

<details>
<summary><strong>7. Package / Class Diagram</strong></summary>

```mermaid
classDiagram
    class ArticleController {
        +index()
        +create()
        +store(Request)
        +edit(Article)
        +update(Request, Article)
        +destroy(Article)
    }
    class CommentController {
        +store(Request)
        +destroy(Comment)
    }
    class RatingController {
        +upsert(Request)
    }
    class Article {
        +scopeFilter()
        +author()
        +genres()
        +comments()
        +ratings()
    }
    
    ArticleController ..> Article : Manages
    CommentController ..> Article : Attaches
    RatingController ..> Article : Attaches
```
</details>

<details>
<summary><strong>8. Collaboration Diagram (Store Article Flow)</strong></summary>

```mermaid
flowchart LR
    A["ArticleController@store"] --> B{Validate Request}
    B -- Valid --> C[Extract TipTap JSON]
    B -- Invalid --> X[Return Errors]
    C --> D[Handle Image Uploads]
    D --> E[Save to Local Storage]
    E --> F[Create Article Record]
    F --> G[Attach Genre IDs]
    G --> H[Redirect to Dashboard]
```
</details>

---

## ⚙️ Local Development Setup

### Prerequisites
- PHP 8.2+
- Composer
- Node.js (v18+) & NPM

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/AbirHasanArko/MindScribe.git
   cd MindScribe
   ```

2. **Install Dependencies:**
   ```bash
   composer install
   npm install
   ```

3. **Environment Setup:**
   ```bash
   cp .env.example .env
   php artisan key:generate
   ```

4. **Storage Link:**
   ```bash
   php artisan storage:link
   ```

5. **Database Migration & Seeding:**
   ```bash
   php artisan migrate --seed
   ```

6. **Compile Frontend & Start Server:**
   ```bash
   npm run dev
   php artisan serve
   ```
   Visit `http://localhost:8000` in your browser.

---

## 📜 License

MindScribe is open-sourced software licensed under the [MIT license](https://opensource.org/licenses/MIT).
