# Project Requirements Document (PRD)

## Resume-Based Project Recommendation System

**Document status:** Draft v1.0\
**Project type:** Portfolio / full-stack application\
**Primary language:** Python\
**Backend framework:** FastAPI\
**Database access:** SQLAlchemy\
**Frontend:** HTML, CSS, and lightweight JavaScript\
**Database:** SQLite for local development; PostgreSQL recommended for
production\
**Source control and public project repository:** Git and GitHub

------------------------------------------------------------------------

## 1. Project Overview

### 1.1 Project summary

The Resume-Based Project Recommendation System is a web application that
accepts a user's resume as a PDF, extracts the skills stated in that
resume, and recommends a suitable project at one of three difficulty
levels:

-   **Beginner project**
-   **Intermediate project**
-   **Advanced project**

Recommendations must be based on the skills identified in the uploaded
resume. The application should not assume that a user has a skill that
is not supported by the resume text. Each recommendation should explain
which extracted skills make the project relevant.

### 1.2 Problem statement

Learners and job seekers often know some technical skills but are unsure
what project to build next. Generic project lists may be too easy, too
difficult, or unrelated to their current abilities.

This application aims to make project selection more relevant by using
the skills explicitly mentioned in a user's resume and mapping those
skills to projects at different difficulty levels.

### 1.3 Project goal

Build a working, publicly documented full-stack Python application that
demonstrates:

-   Python programming and application structure
-   SQL and relational database concepts
-   Git and GitHub workflows
-   REST API development using FastAPI
-   Database integration using SQLAlchemy
-   Basic frontend development using HTML and CSS
-   Practical system design, including component boundaries, data flow,
    validation, and error handling

### 1.4 Guiding principle

**Recommend projects using only skills found in the uploaded resume.**

The system may normalize equivalent skill names (for example,
`PostgreSQL` and `Postgres`) but must not silently add skills that are
not present in the resume. If a project requires skills beyond the
extracted skills, those skills must be clearly marked as additional
learning suggestions rather than existing user skills.

------------------------------------------------------------------------

## 2. Goals and Non-Goals

### 2.1 Goals

1.  Allow a user to upload a resume in PDF format only.
2.  Validate the uploaded file before processing it.
3.  Extract readable text from the PDF.
4.  identify technical skills from the extracted resume text.
5.  Normalize skill names and remove duplicates.
6.  Recommend one project for each of the three difficulty levels, where
    the available project catalogue permits it.
7.  Explain why each project was recommended by showing the matching
    resume skills.
8.  Persist project catalogue data and recommendation history using
    SQLAlchemy.
9.  Provide a simple, responsive HTML/CSS interface.
10. Expose the main functionality through documented FastAPI endpoints.
11. Include tests, setup instructions, and a public GitHub repository.

### 2.2 Non-goals for the first version

The MVP will not:

-   Accept DOC, DOCX, image, or plain-text resume uploads.
-   Generate a complete project implementation for the user.
-   Automatically create a GitHub repository for each user.
-   Rank candidates for employment or make hiring decisions.
-   Infer proficiency or years of experience from a skill name alone.
-   Guarantee that a resume parser will understand every resume layout.
-   Require user registration or login.
-   Use a paid AI service as a mandatory dependency.
-   Recommend a project based on skills that are absent from the resume.

These can be considered as future enhancements.

------------------------------------------------------------------------

## 3. Target Users and Main Use Case

### 3.1 Target users

-   Students learning software development
-   Beginners building their first technical portfolio
-   Job seekers looking for portfolio project ideas
-   Developers who want to practise skills already listed on their
    resume

### 3.2 Primary user story

> As a user, I want to upload my resume as a PDF and receive beginner,
> intermediate, and advanced project recommendations based on the skills
> found in that resume, so that I can choose a project appropriate to my
> current skill set.

### 3.3 Supporting user stories

-   As a user, I want to see which skills the application extracted so I
    can check whether the extraction is accurate.
-   As a user, I want each recommendation to show matching skills so I
    understand why it was selected.
-   As a user, I want a useful error message if my file is not a valid
    or readable PDF.
-   As a user, I want to use the application from a desktop or mobile
    browser.
-   As a maintainer, I want to add or update project records without
    rewriting the recommendation logic.

------------------------------------------------------------------------

## 4. End-to-End User Flow

The application follows the flow in the supplied project sketch:

1.  The user opens the application.
2.  The user uploads a resume in PDF format.
3.  The backend validates the file type, size, and readability.
4.  The backend extracts text from the PDF.
5.  The skill extraction module identifies skills explicitly mentioned
    in the text.
6.  The application normalizes the extracted skills and removes
    duplicates.
7.  The recommendation engine compares the extracted skills with the
    skills associated with projects in the project catalogue.
8.  The application selects recommendations for three levels:
    -   Beginner
    -   Intermediate
    -   Advanced
9.  The frontend displays the extracted skills and the three
    recommendations.
10. Each recommendation includes a title, description, difficulty,
    matching skills, and a short explanation.

If no skills are detected, the application should not invent
recommendations. It should explain that no supported skills were found
and ask the user to upload a clearer or more complete PDF.

------------------------------------------------------------------------

## 5. Functional Requirements

Priority definitions:

-   **Must:** Required for the MVP.
-   **Should:** Important, but can follow the first working version.
-   **Could:** Optional enhancement.

### FR-01: PDF resume upload

**Priority:** Must

-   The upload interface must accept PDF files only.
-   The backend must independently validate the file; frontend file
    restrictions are not sufficient.
-   The backend must reject unsupported extensions and content types.
-   The backend must enforce a configurable maximum upload size.
-   The application must return a clear error for an empty, corrupt,
    password-protected, or unreadable PDF.
-   The original uploaded file should not be retained after processing
    in the MVP unless there is a clear product need and the user is
    informed.

**Acceptance criteria**

-   A valid, readable PDF can be submitted.
-   A non-PDF file is rejected.
-   A file larger than the configured limit is rejected.
-   An invalid PDF produces a helpful error response rather than an
    unhandled server error.

### FR-02: PDF text extraction

**Priority:** Must

-   Extract text from the uploaded PDF using a Python PDF
    text-extraction library.
-   Keep PDF parsing in a separate service/module so the implementation
    can be changed later.
-   Detect when a PDF contains no extractable text.
-   Return a suitable message when the PDF appears to be scanned and
    requires OCR.

**Acceptance criteria**

-   Text can be extracted from a normal text-based PDF.
-   An empty extraction result is handled explicitly.
-   The application does not treat a failed extraction as a successful
    empty-skill result.

**MVP limitation:** OCR for scanned PDFs is not included unless added as
a later feature.

### FR-03: Skill extraction

**Priority:** Must

-   Identify technical skills explicitly mentioned in extracted resume
    text.
-   Begin with a maintained skill dictionary and matching rules.
-   Support common spelling variants and aliases.
-   Normalize case and whitespace.
-   Avoid duplicate skills in the final list.
-   Keep the original matched text or evidence snippet where practical,
    to help users understand why a skill was detected.
-   Do not infer skill proficiency solely from the presence of a skill
    name.

**Illustrative skill categories**

-   Programming languages: Python, Java, JavaScript, C++
-   Databases: SQL, MySQL, PostgreSQL, SQLite
-   Backend: FastAPI, Flask, Django
-   Frontend: HTML, CSS, JavaScript
-   Tools and collaboration: Git, GitHub
-   Concepts: REST API, data structures, system design

The dictionary is configurable and should be expanded as the project
grows.

**Acceptance criteria**

-   A skill explicitly present in the resume is detected when it exists
    in the configured dictionary.
-   Equivalent aliases map to one canonical skill.
-   Repeated mentions produce one skill in the final list.
-   Skills absent from the resume are not added to the extracted-skill
    list.

### FR-04: Project catalogue

**Priority:** Must

The application must maintain a catalogue of project ideas in the
database.

Each project should include:

-   Project ID
-   Project title
-   Short description
-   Difficulty level (`beginner`, `intermediate`, or `advanced`)
-   Required or relevant skills
-   Optional skills
-   Expected learning outcomes
-   Suggested features or milestones
-   Estimated effort (optional)
-   Active/inactive status

The initial catalogue should contain enough projects at each difficulty
level to make recommendations meaningful. Seed data should be provided
so the application works immediately after setup.

### FR-05: Recommendation engine

**Priority:** Must

-   Compare the user's extracted skills with each project's required and
    relevant skills.
-   Generate recommendations separately for beginner, intermediate, and
    advanced difficulty levels.
-   Prefer projects with stronger overlap with the extracted skills.
-   Use a deterministic scoring approach in the MVP so results are
    explainable and testable.
-   Never claim that the user has a skill that was not extracted from
    the resume.
-   If no project at a particular level has a meaningful skill match,
    return an explicit "no suitable match" result for that level rather
    than fabricating a match.

**Suggested MVP scoring model**

For each project:

-   `matched_required`: number of required skills found in the resume.
-   `total_required`: number of required skills for the project.
-   `matched_optional`: number of optional skills found in the resume.

A simple score can be calculated as:

`score = (matched_required / total_required) * 0.8 + optional_match_ratio * 0.2`

If a project has no optional skills, the optional component should be
treated as zero. The exact weights should be constants in the
recommendation service and covered by tests.

The application should also apply a minimum match rule. For example, a
project may be eligible only if at least one required skill matches.
This threshold should be configurable.

**Selection behaviour**

-   Return the highest-scoring eligible project for each difficulty
    level.
-   Use a stable tie-breaker, such as project ID or title, so repeated
    requests with the same data produce predictable results.
-   Consider returning the top three projects per level in a later
    iteration; the initial flow can return one per level.

**Important distinction:** A project can be a learning opportunity even
if it requires additional skills. In that case, show the missing skills
separately as "skills to learn," not as skills already present in the
resume.

### FR-06: Recommendation explanation

**Priority:** Must

Each recommendation must include:

-   Project title
-   Difficulty level
-   Project description
-   Matching skills found in the resume
-   Additional skills to learn, if applicable
-   Recommendation score or a human-readable match label
-   A short explanation of why the project was selected
-   Suggested first milestones or features

Example explanation:

> Recommended because your resume mentions Python, SQL, and Git. These
> skills align with the core requirements of this project. You may need
> to learn FastAPI to complete the optional API milestone.

The explanation must be based on actual matching data from the
recommendation engine.

### FR-07: Results interface

**Priority:** Must

The results page should show:

1.  A success message after processing.
2.  Extracted skills as readable tags or a simple list.
3.  Three clearly separated sections:
    -   Beginner project
    -   Intermediate project
    -   Advanced project
4.  The matching skills and explanation for each project.
5.  A useful empty state when a level has no suitable recommendation.
6.  An option to upload another resume.

### FR-08: Error handling and validation

**Priority:** Must

The application must handle:

-   Missing file
-   Unsupported file type
-   File exceeding the upload limit
-   Corrupt or password-protected PDF
-   PDF with no extractable text
-   No skills detected
-   No matching projects
-   Database connection or query failure
-   Unexpected server error

Errors returned by the API should use consistent JSON structures and
suitable HTTP status codes.

### FR-09: Project catalogue management

**Priority:** Should

For the MVP, project records can be loaded through database seed
scripts. A protected administrative interface is not required.

A later version may provide CRUD endpoints or an admin interface to
create, edit, deactivate, and delete project catalogue entries.

### FR-10: Recommendation history

**Priority:** Should

The database design should allow a recommendation request to be recorded
with:

-   Creation timestamp
-   Extracted skills
-   Selected project IDs
-   Scores and match details

Because the MVP does not require accounts, history may be stored without
a user identity or may be disabled initially. Do not store the original
resume PDF by default.

------------------------------------------------------------------------

## 6. Non-Functional Requirements

### 6.1 Usability

-   The upload process should be understandable without technical
    knowledge.
-   Validation messages should tell the user what to do next.
-   Results should be readable on common desktop and mobile screen
    sizes.
-   The interface should use clear labels and accessible form controls.

### 6.2 Performance

-   A normal text-based resume should be processed within a few seconds
    under ordinary local or small-host conditions.
-   Upload size and PDF page count should be bounded through
    configuration.
-   Database queries should avoid unnecessary repeated reads.
-   Performance targets should be measured rather than treated as
    guaranteed hosting limits.

### 6.3 Security and privacy

-   Validate uploaded files on the server.
-   Do not trust the filename or browser-provided content type.
-   Set a maximum upload size and, where practical, a maximum page
    count.
-   Store uploads temporarily only when needed and remove temporary
    files after processing.
-   Do not log full resume text or sensitive personal information.
-   Keep secrets and database credentials in environment variables.
-   Use parameterized ORM/database operations.
-   Configure CORS narrowly for the deployed frontend origin.
-   Add rate limiting if the application becomes publicly accessible and
    receives meaningful traffic.
-   Do not execute files or embedded content from uploaded PDFs.
-   Provide a short privacy notice explaining how resume content is
    processed.

### 6.4 Reliability and maintainability

-   Separate API routes, business logic, database access, and PDF
    parsing.
-   Use configuration through environment variables.
-   Include automated tests for the main business rules.
-   Use database migrations when moving beyond a simple local prototype.
-   Provide clear installation and run instructions in the repository
    README.

### 6.5 Compatibility

-   Support current versions of common desktop and mobile browsers.
-   Use standard HTML and CSS.
-   Keep the frontend independent of backend implementation details by
    communicating through the API.

------------------------------------------------------------------------

## 7. Recommended Technology Stack

  -----------------------------------------------------------------------
  Layer                   Technology              Purpose
  ----------------------- ----------------------- -----------------------
  Language                Python                  Backend and
                                                  recommendation logic

  API                     FastAPI                 REST API and request
                                                  validation

  ASGI server             Uvicorn                 Run the FastAPI
                                                  application

  ORM                     SQLAlchemy              Database models and
                                                  queries

  Database                SQLite initially;       Store project catalogue
                          PostgreSQL for          and recommendation data
                          deployment              

  PDF parsing             PyMuPDF or pypdf        Extract text from PDFs

  Validation              Pydantic (integrated    Validate API
                          with FastAPI)           request/response data

  Frontend                HTML, CSS, lightweight  Upload form and results
                          JavaScript              display

  Testing                 pytest and FastAPI      Unit and API tests
                          TestClient              

  Version control         Git                     Track source changes

  Hosting/source          GitHub                  Public source code,
  repository                                      documentation, and
                                                  issue tracking
  -----------------------------------------------------------------------

Use compatible, pinned dependency versions in `requirements.txt` or a
project dependency manager.

------------------------------------------------------------------------

## 8. High-Level System Architecture

### 8.1 Components

1.  **Frontend**
    -   Displays the upload form.
    -   Sends the PDF to the backend.
    -   Displays extracted skills and recommendations.
    -   Shows validation and processing errors.
2.  **FastAPI application**
    -   Receives HTTP requests.
    -   Validates incoming requests.
    -   Coordinates the PDF, skill extraction, and recommendation
        services.
    -   Returns structured JSON responses.
3.  **PDF processing service**
    -   Reads the uploaded PDF.
    -   Extracts text.
    -   Reports unreadable or unsupported documents.
4.  **Skill extraction service**
    -   Matches text against the skill dictionary.
    -   Normalizes aliases.
    -   Returns canonical skill names and evidence.
5.  **Recommendation service**
    -   Loads eligible projects.
    -   Calculates match scores.
    -   Selects a recommendation for each difficulty level.
    -   Produces explanations and missing-skill lists.
6.  **Database layer**
    -   Uses SQLAlchemy models and sessions.
    -   Stores the project catalogue and, optionally, recommendation
        history.

### 8.2 Request flow

``` text
Browser
  |
  | POST /api/v1/recommendations (PDF)
  v
FastAPI route
  |
  v
File validation
  |
  v
PDF text extraction
  |
  v
Skill extraction and normalization
  |
  v
Recommendation service <---- SQLAlchemy ----> SQL database
  |
  v
Structured recommendation response
  |
  v
Browser renders skills and project recommendations
```

### 8.3 Suggested backend folder structure

``` text
project-recommendation-system/
|
├── app/
│   ├── main.py
│   ├── core/
│   │   └── config.py
│   ├── api/
│   │   └── routes/
│   │       ├── health.py
│   │       └── recommendations.py
│   ├── db/
│   │   ├── base.py
│   │   ├── session.py
│   │   └── models/
│   │       ├── project.py
│   │       └── recommendation.py
│   ├── schemas/
│   │   ├── project.py
│   │   └── recommendation.py
│   ├── services/
│   │   ├── pdf_service.py
│   │   ├── skill_extractor.py
│   │   └── recommendation_service.py
│   └── data/
│       ├── skill_dictionary.py
│       └── seed_projects.py
|
├── frontend/
│   ├── index.html
│   ├── results.html
│   ├── css/
│   │   └── styles.css
│   └── js/
│       └── app.js
|
├── tests/
│   ├── test_pdf_service.py
│   ├── test_skill_extractor.py
│   ├── test_recommendations.py
│   └── test_api.py
|
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── PRD.md
```

This is a suggested structure, not a requirement to create every file on
the first day. Start small and introduce modules as the application
grows.

------------------------------------------------------------------------

## 9. Database Requirements and Initial Data Model

Use SQLAlchemy declarative models. A relational design is recommended
because projects, skills, and recommendations have clear relationships.

### 9.1 `projects` table

  Column              Suggested type         Description
  ------------------- ---------------------- ----------------------------------------
  id                  Integer, primary key   Unique project ID
  title               String                 Project name
  description         Text                   Project summary
  difficulty          String or enum         beginner, intermediate, advanced
  learning_outcomes   Text                   What the user will practise
  milestones          Text or JSON           Suggested project milestones
  is_active           Boolean                Whether the project can be recommended
  created_at          DateTime               Record creation time

### 9.2 `skills` table

  -----------------------------------------------------------------------
  Column                  Suggested type          Description
  ----------------------- ----------------------- -----------------------
  id                      Integer, primary key    Unique skill ID

  name                    String, unique          Canonical skill name

  category                String                  Language, database,
                                                  framework, tool,
                                                  concept, etc.
  -----------------------------------------------------------------------

### 9.3 `project_skills` association table

This many-to-many table connects projects and skills.

  Column             Suggested type   Description
  ------------------ ---------------- --------------------------
  project_id         Foreign key      References `projects.id`
  skill_id           Foreign key      References `skills.id`
  requirement_type   String           `required` or `optional`

A composite primary key on (`project_id`, `skill_id`) can prevent
duplicate associations.

### 9.4 `recommendation_runs` table (optional for MVP)

  -----------------------------------------------------------------------
  Column                  Suggested type          Description
  ----------------------- ----------------------- -----------------------
  id                      Integer, primary key    Unique recommendation
                                                  request

  created_at              DateTime                Request timestamp

  extracted_skills        JSON or related rows    Skills detected for the
                                                  request
  -----------------------------------------------------------------------

### 9.5 `recommendation_items` table (optional for MVP)

  Column                  Suggested type         Description
  ----------------------- ---------------------- -------------------------------
  id                      Integer, primary key   Unique recommendation item
  recommendation_run_id   Foreign key            References recommendation run
  project_id              Foreign key            References selected project
  score                   Float                  Match score
  matched_skills          JSON or related rows   Skills that matched
  missing_skills          JSON or related rows   Additional skills to learn

**Design note:** For a small MVP, JSON columns can simplify storing a
snapshot of match details. If querying individual skill matches becomes
important, use normalized association tables instead.

### 9.6 Database rules

-   Project difficulty must be one of the supported values.
-   Project titles should not be empty.
-   Canonical skill names should be unique.
-   Project-skill associations should not be duplicated.
-   Only active projects should be considered by the recommendation
    service.

------------------------------------------------------------------------

## 10. API Requirements

Use a versioned prefix such as `/api/v1`.

### 10.1 Health endpoint

**Endpoint:** `GET /api/v1/health`

Purpose: Confirm that the API is running.

Example response:

``` json
{
  "status": "ok"
}
```

### 10.2 Create recommendations

**Endpoint:** `POST /api/v1/recommendations`

**Content type:** `multipart/form-data`

**Input:**

-   `file`: PDF resume

**Successful response example:**

``` json
{
  "extracted_skills": [
    "Python",
    "SQL",
    "Git",
    "GitHub",
    "HTML",
    "CSS"
  ],
  "recommendations": [
    {
      "difficulty": "beginner",
      "project": {
        "id": 1,
        "title": "Personal Expense Tracker",
        "description": "Build an application to record and review expenses."
      },
      "matched_skills": ["Python", "SQL"],
      "missing_skills": [],
      "score": 0.9,
      "reason": "Your resume mentions Python and SQL, which match this project's core skills."
    },
    {
      "difficulty": "intermediate",
      "project": {
        "id": 7,
        "title": "Resume Project Recommendation API",
        "description": "Build an API that analyses resume skills and recommends projects."
      },
      "matched_skills": ["Python", "SQL", "Git"],
      "missing_skills": ["FastAPI"],
      "score": 0.8,
      "reason": "Your resume includes Python, SQL, and Git. FastAPI is an additional skill to learn for this project."
    },
    {
      "difficulty": "advanced",
      "project": {
        "id": 12,
        "title": "Project Discovery Platform",
        "description": "Build a modular platform with project matching and persistent data."
      },
      "matched_skills": ["Python", "SQL", "GitHub"],
      "missing_skills": ["System Design"],
      "score": 0.7,
      "reason": "Your resume includes several relevant development skills; System Design is an additional learning area."
    }
  ]
}
```

The project names and scores above are illustrative response examples,
not preselected mandatory catalogue entries. Actual results must come
from the database and scoring logic.

### 10.3 Error response examples

Unsupported file:

``` json
{
  "detail": {
    "code": "UNSUPPORTED_FILE_TYPE",
    "message": "Please upload a PDF file."
  }
}
```

No extractable text:

``` json
{
  "detail": {
    "code": "PDF_TEXT_NOT_FOUND",
    "message": "We could not extract text from this PDF. If it is scanned, upload a text-based PDF or use an OCR-enabled version."
  }
}
```

No detected skills:

``` json
{
  "detail": {
    "code": "NO_SKILLS_DETECTED",
    "message": "No supported skills were found in the resume. Check that the PDF contains selectable text and lists your technical skills."
  }
}
```

### 10.4 Suggested HTTP status codes

  Status   Meaning
  -------- ----------------------------------------------------
  200      Recommendations generated successfully
  400      Missing or invalid request input
  413      Upload exceeds the size limit
  415      Unsupported file type
  422      PDF cannot be processed or has no extractable text
  500      Unexpected application error
  503      Required database or service is unavailable

Use consistent error codes and messages so the frontend can display
understandable feedback.

### 10.5 API documentation

FastAPI's generated OpenAPI documentation should be available through
its standard Swagger UI and ReDoc routes in development. Document how to
access these in the README.

------------------------------------------------------------------------

## 11. Frontend Requirements

### 11.1 Upload page

The upload page should contain:

-   Application name and a short description
-   A clear instruction to upload a PDF resume
-   A file input restricted to PDF selection in the browser
-   A submit button
-   A visible maximum file-size note
-   A loading state while the backend processes the resume
-   An error area for validation and processing messages

### 11.2 Results page or results section

Display:

-   Extracted skills
-   Beginner recommendation
-   Intermediate recommendation
-   Advanced recommendation
-   Matching skills
-   Additional skills to learn
-   Explanation of each recommendation
-   Suggested milestones
-   Button or link to analyse another resume

### 11.3 Visual and accessibility expectations

-   Use a consistent colour palette and readable typography.
-   Use semantic HTML elements.
-   Associate labels with form inputs.
-   Ensure keyboard navigation works.
-   Use sufficient colour contrast.
-   Make layouts responsive using CSS.
-   Do not rely on colour alone to communicate difficulty or errors.

### 11.4 Frontend/backend integration

The frontend should submit the PDF to the FastAPI endpoint using `fetch`
and `FormData`. It should handle both successful JSON responses and API
errors. Do not manually set the multipart `Content-Type` header when
using browser `FormData`; allow the browser to set the boundary.

------------------------------------------------------------------------

## 12. Initial Project Catalogue Strategy

Seed the database with a varied set of project ideas across all three
levels.

Examples to consider:

  -----------------------------------------------------------------------
  Difficulty              Example project         Possible relevant
                                                  skills
  ----------------------- ----------------------- -----------------------
  Beginner                Personal Expense        Python, SQL
                          Tracker                 

  Beginner                To-Do List Web App      Python, HTML, CSS

  Beginner                GitHub Repository       Python, Git, GitHub
                          Activity Dashboard      

  Intermediate            Resume-Based Project    Python, FastAPI, SQL,
                          Recommendation API      SQLAlchemy

  Intermediate            Job Application Tracker Python, FastAPI, SQL,
                                                  HTML, CSS

  Intermediate            Book Review API         Python, FastAPI,
                                                  SQLAlchemy

  Advanced                Project Discovery       Python, FastAPI, SQL,
                          Platform                SQLAlchemy, System
                                                  Design

  Advanced                Multi-user Learning     Python, FastAPI, SQL,
                          Management Platform     Git, System Design

  Advanced                Scalable Recommendation Python, SQL, FastAPI,
                          Service                 System Design
  -----------------------------------------------------------------------

These are seed-data examples. The catalogue should define required and
optional skills explicitly, and the recommendation engine must use those
records rather than hardcoded project names.

The advanced examples may include skills beyond a user's resume. Display
those as learning requirements, not as existing user capabilities.

------------------------------------------------------------------------

## 13. Testing and Quality Assurance

### 13.1 Unit tests

Test the following independently:

**PDF service** - Valid text-based PDF - Invalid PDF content - Empty
PDF - PDF with no extractable text - File-size validation

**Skill extraction** - Exact skill match - Case-insensitive match -
Alias normalization - Duplicate removal - Skill absent from resume -
Similar words that should not cause false matches

**Recommendation service** - Correct difficulty grouping - Correct
required-skill matching - Optional-skill scoring - No-match behaviour -
Stable tie-breaking - Missing skills are labelled as learning
requirements - Inactive projects are excluded

### 13.2 API tests

-   Health endpoint returns success.
-   Valid PDF upload returns extracted skills and recommendations.
-   Non-PDF upload is rejected.
-   Missing file is rejected.
-   Invalid PDF returns a controlled error.
-   No-skills result is handled correctly.
-   Database errors do not expose secrets or stack traces to users.

### 13.3 Frontend checks

-   Upload control accepts PDF selection.
-   Loading state appears during processing.
-   Results render for all three levels.
-   Empty and error states are readable.
-   Layout works on mobile and desktop.
-   Another resume can be submitted after a completed request.

### 13.4 Definition of done

A feature is complete when:

-   Its expected behaviour is implemented.
-   Relevant tests pass.
-   Errors are handled.
-   Code is committed to Git.
-   Any setup or usage change is documented.

------------------------------------------------------------------------

## 14. Git and GitHub Requirements

### 14.1 Git workflow

-   Initialize a Git repository at the project root.
-   Commit small, logical changes.
-   Use descriptive commit messages.
-   Use branches for larger features when practical.
-   Keep generated files, virtual environments, local databases, and
    secrets out of version control.

Example commit sequence:

``` text
chore: initialize project structure
feat: add FastAPI health endpoint
feat: add SQLAlchemy project models
feat: implement PDF text extraction
feat: implement resume skill extraction
feat: add project recommendation scoring
feat: build HTML and CSS upload interface
test: add API and recommendation tests
docs: add setup and architecture documentation
```

### 14.2 GitHub repository

Create a public repository with:

-   Clear project name and description
-   `README.md` with features, architecture, setup, and screenshots
-   `PRD.md`
-   Source code
-   Tests
-   Dependency file
-   `.env.example`
-   `.gitignore`
-   Optional architecture diagram

### 14.3 Repository safety

Never commit:

-   `.env` files containing real credentials
-   API keys or passwords
-   Uploaded resumes
-   Personal resume text or test data containing real personal
    information
-   Local database files containing user data
-   Virtual environment folders

Use synthetic sample resumes for tests and demonstrations.

### 14.4 Making the project publicly accessible

A public GitHub repository makes the source code accessible. It does
**not**, by itself, run the application as a public website. Public
deployment is a separate task.

For a live demo, deploy the FastAPI backend and serve the frontend from
the same application or a separate static hosting service. Configure the
production database and environment variables securely. Add the live
demo URL to the README after deployment.

------------------------------------------------------------------------

## 15. Development Milestones

Build the project incrementally. Each milestone should leave the code in
a runnable state.

### Milestone 1: Project setup

-   Create the GitHub repository.
-   Create and activate a Python virtual environment.
-   Add the initial folder structure.
-   Install FastAPI, Uvicorn, SQLAlchemy, PDF parsing, and test
    dependencies.
-   Create the FastAPI application.
-   Add the health endpoint.

**Deliverable:** A running FastAPI application with a documented local
setup.

### Milestone 2: Database and project catalogue

-   Configure SQLAlchemy.
-   Create database session management.
-   Create project and skill models.
-   Create the project-skill association.
-   Add seed data for all three difficulty levels.
-   Verify records can be queried.

**Deliverable:** A database-backed project catalogue.

### Milestone 3: PDF upload and extraction

-   Create the upload endpoint.
-   Validate PDF input and file size.
-   Extract text from valid PDFs.
-   Add clear handling for unreadable and scanned PDFs.
-   Add tests.

**Deliverable:** An endpoint that safely accepts a PDF and extracts
text.

### Milestone 4: Skill extraction

-   Create the skill dictionary.
-   Implement matching and alias normalization.
-   Remove duplicates.
-   Return evidence for detected skills.
-   Test positive and negative matches.

**Deliverable:** A reusable skill extraction service.

### Milestone 5: Recommendation engine

-   Load active projects from the database.
-   Implement the scoring formula.
-   Select recommendations by difficulty.
-   Generate matching-skill and missing-skill lists.
-   Generate explanations.
-   Test no-match and tie cases.

**Deliverable:** A deterministic recommendation service.

### Milestone 6: Frontend

-   Build the upload page with HTML and CSS.
-   Connect it to the API.
-   Add loading and error states.
-   Render extracted skills and the three project levels.
-   Make the layout responsive.

**Deliverable:** A complete browser-based user journey.

### Milestone 7: Integration and quality

-   Test the complete upload-to-results flow.
-   Fix integration issues.
-   Review validation and privacy handling.
-   Add API and usage documentation.
-   Confirm that no secrets or personal data are committed.

**Deliverable:** A tested MVP ready for a public code repository.

### Milestone 8: GitHub publication and optional deployment

-   Push the code to a public GitHub repository.
-   Add README instructions and screenshots.
-   Verify a clean clone can be installed and run.
-   Optionally deploy the application and add a live demo link.

**Deliverable:** A public, documented portfolio project.

------------------------------------------------------------------------

## 16. Risks and Mitigations

  -----------------------------------------------------------------------
  Risk                    Impact                  Mitigation
  ----------------------- ----------------------- -----------------------
  Resume uses a complex   Text extraction may     Explain text-based PDF
  or scanned layout       fail                    requirement; consider
                                                  OCR later

  Skill matching produces Irrelevant              Use word-boundary-aware
  false positives         recommendations         matching, aliases, and
                                                  tests

  Skill dictionary is     Valid skills may be     Keep dictionary modular
  incomplete              missed                  and easy to extend

  Project catalogue is    Weak or repetitive      Seed several projects
  too small               recommendations         per level and expand
                                                  over time

  Recommendation score is User may overestimate   Explain matches and
  misleading              suitability             missing skills; label
                                                  score as a heuristic

  Uploaded resume         Privacy exposure        Process temporarily,
  contains personal                               avoid logging content,
  information                                     and do not commit
                                                  uploads

  Public deployment       Availability or         Enforce limits,
  receives abusive        security issue          validate files, and
  uploads                                         consider rate limiting

  GitHub is mistaken for  Application is not      Document repository
  application hosting     reachable as a website  publication and live
                                                  deployment as separate
                                                  activities
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 17. Success Metrics

The MVP is successful when:

1.  A user can upload a valid PDF through the browser.
2.  The backend extracts text without crashing.
3.  Skills explicitly present in a supported test resume are detected
    and normalized correctly.
4.  The system returns beginner, intermediate, and advanced
    recommendation slots.
5.  Each returned recommendation includes evidence-based matching skills
    and an explanation.
6.  No-match cases are handled honestly.
7.  The project catalogue is stored and queried through SQLAlchemy.
8.  Automated tests cover the core PDF, skill extraction,
    recommendation, and API behaviours.
9.  A new developer can run the application by following the README.
10. The complete source code and PRD are available in a public GitHub
    repository without secrets or personal resume data.

Suggested measurable quality targets for the test set:

-   100% pass rate for the defined automated test suite.
-   At least 90% precision on a small, manually labelled
    skill-extraction test set before calling the extractor reliable for
    the supported dictionary.
-   Successful processing of the agreed sample text-based PDFs within
    the configured upload limits.

These targets should be evaluated against a documented test dataset;
they are not guarantees for arbitrary resumes.

------------------------------------------------------------------------

## 18. Future Enhancements

Potential features after the MVP:

-   OCR support for scanned PDF resumes.
-   DOCX resume support.
-   User accounts and saved recommendation history.
-   Multiple recommendations per difficulty level.
-   User feedback to improve project ranking.
-   Skill categories and proficiency levels, only when supported by
    explicit user input or reliable evidence.
-   Admin interface for managing project catalogue entries.
-   Search and filters for project recommendations.
-   Links to learning resources for missing skills.
-   More advanced matching approaches, while preserving explanations.
-   Docker-based local development and deployment.
-   CI workflow using GitHub Actions.
-   Monitoring, structured logs, and production rate limiting.

------------------------------------------------------------------------

## 19. Key Product Decisions

The following decisions define the first release:

1.  **Input format:** PDF only.
2.  **Source of skills:** Skills explicitly detected in the uploaded
    resume.
3.  **Recommendation levels:** One recommendation slot each for
    beginner, intermediate, and advanced.
4.  **Recommendation method:** Explainable, deterministic skill
    matching.
5.  **Backend:** Python with FastAPI.
6.  **Database integration:** SQLAlchemy.
7.  **Frontend:** HTML and CSS with lightweight JavaScript for API
    communication.
8.  **Database choice:** SQLite for the simplest local MVP; PostgreSQL
    for a deployed multi-user application.
9.  **User accounts:** Not required for MVP.
10. **Resume storage:** Do not retain the original PDF by default.
11. **Source publication:** Public GitHub repository.
12. **Live hosting:** Optional and separate from publishing the source
    repository.

------------------------------------------------------------------------

## 20. MVP Acceptance Checklist

Use this checklist before considering version 1 complete.

-   [ ] FastAPI application starts locally.
-   [ ] Health endpoint works.
-   [ ] SQLAlchemy connects to the configured database.
-   [ ] Project and skill tables are created.
-   [ ] Seed data includes beginner, intermediate, and advanced
    projects.
-   [ ] Browser accepts PDF selection.
-   [ ] Backend rejects non-PDF uploads.
-   [ ] Backend enforces a file-size limit.
-   [ ] PDF text extraction works for supported text-based PDFs.
-   [ ] Unreadable or scanned PDFs receive a clear response.
-   [ ] Skill extraction detects supported skills from resume text.
-   [ ] Aliases and duplicates are normalized.
-   [ ] Recommendation engine scores projects using database catalogue
    data.
-   [ ] One recommendation slot is returned for each difficulty level
    when a suitable match exists.
-   [ ] No-match cases are explained without inventing skills or
    projects.
-   [ ] Each recommendation displays matched and missing skills.
-   [ ] Frontend displays results and errors clearly.
-   [ ] Automated tests pass.
-   [ ] README includes installation and run instructions.
-   [ ] `.env.example` and `.gitignore` are present.
-   [ ] No secrets, real resumes, or personal data are committed.
-   [ ] PRD and source code are pushed to a public GitHub repository.

------------------------------------------------------------------------

## 21. Final Product Summary

The Resume-Based Project Recommendation System is a Python full-stack
project that turns a PDF resume into explainable project
recommendations. It validates and reads the PDF, extracts only skills
supported by the resume, compares those skills with a database-backed
project catalogue, and presents beginner, intermediate, and advanced
project suggestions through a simple web interface.

The MVP demonstrates Python, SQL, Git, GitHub, FastAPI, SQLAlchemy,
HTML, CSS, and practical system design while keeping the recommendation
process transparent, testable, and privacy-conscious.
