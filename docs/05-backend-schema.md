# PS#5 Backend Schema (PostgreSQL 16): AI Application Validation and Document Authentication

> **Project context (shared across all 6 files):** AICTE hackathon, Problem Statement #5. Institutions upload documents (Fire Safety NOC, Land Deed, Architect Certificate, Bank FDR) during the annual Extension of Approval (EoA) cycle. The system extracts fields, runs rule checks, cross-checks values against the application form and across documents, detects document reuse across institutions, runs soft forensic signals, and gives scrutiny officers a verdict plus visible evidence.
>
> **Sibling files:** 01-prd.md, 02-app-flow.md, 03-trd.md, 04-ui-ux-brief.md, 05-backend-schema.md, 06-implementation-plan.md
>
> **Locked decisions (do not contradict these in any file):**
> - Decision support, not adjudication. The system recommends, humans decide.
> - Hard findings (rule checks, form-vs-document, cross-document, duplicate reuse) vs soft signals (metadata, local ELA, font/stroke, clone). A soft signal is never a verdict on its own.
> - Template-anchored extraction over OCR output (Surya with Tesseract hin+eng fallback). No LayoutLMv3 fine-tuning.
> - Postgres only for the MVP: job queue via SKIP LOCKED, perceptual-hash lookup. No Redis, Qdrant or MinIO.
> - Dataset: 60 synthetic documents, 4 types, 30 clean (10 deliberately degraded) and 30 tampered, split into dev and blind sets.
> - Rule citations are data with a citation_verified flag. Treat every APH citation as unverified until checked against the real handbook.
> - Effects on PS#1, #3, #4 are a mocked status flag only.
> - Three roles: institution, scrutiny, director.
> - The demo must run offline.

## 1. Entity overview

```
institutions 1--* users
institutions 1--* applications 1--* documents 1--* document_pages
documents 1--* extractions
documents 1--* findings *--0..1 rules
documents 1--* duplicate_matches (-> other documents)
documents 1--* review_decisions
documents 1--* jobs
eval_runs, audit_log: standalone
```

## 2. DDL

```sql
CREATE TYPE user_role AS ENUM ('institution','scrutiny','director');
CREATE TYPE doc_type AS ENUM ('FIRE_NOC','LAND_DEED','ARCHITECT_CERT','BANK_FDR');
CREATE TYPE proc_status AS ENUM ('uploaded','processing','analyzed','failed');
CREATE TYPE review_status AS ENUM ('pending_review','accepted','resubmission_requested','rejected');
CREATE TYPE verdict AS ENUM ('verified','needs_review','flagged');
CREATE TYPE severity AS ENUM ('info','low','medium','high','critical');
CREATE TYPE finding_class AS ENUM ('hard','soft');
CREATE TYPE app_status AS ENUM ('draft','submitted','under_review','on_hold','cleared');

CREATE TABLE institutions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  aicte_code text UNIQUE NOT NULL,
  name text NOT NULL,
  state text, city text,
  created_at timestamptz DEFAULT now()
);

CREATE TABLE users (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  email text UNIQUE NOT NULL,
  name text NOT NULL,
  role user_role NOT NULL,
  institution_id uuid REFERENCES institutions(id),
  pw_hash text NOT NULL,
  created_at timestamptz DEFAULT now()
);

CREATE TABLE applications (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  institution_id uuid NOT NULL REFERENCES institutions(id),
  eoa_cycle text NOT NULL,
  cycle_start date NOT NULL,
  form_data jsonb NOT NULL DEFAULT '{}',
  status app_status NOT NULL DEFAULT 'draft',
  risk_score numeric(5,2),
  created_at timestamptz DEFAULT now(),
  updated_at timestamptz DEFAULT now(),
  UNIQUE (institution_id, eoa_cycle)
);

CREATE TABLE documents (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  application_id uuid NOT NULL REFERENCES applications(id),
  doc_type doc_type NOT NULL,
  version int NOT NULL DEFAULT 1,
  filename text NOT NULL,
  storage_path text NOT NULL,
  sha256 char(64) NOT NULL,
  page_count int,
  scan_quality numeric(3,2),
  proc_status proc_status NOT NULL DEFAULT 'uploaded',
  review_status review_status NOT NULL DEFAULT 'pending_review',
  verdict verdict,
  risk_score numeric(5,2),
  uploaded_by uuid REFERENCES users(id),
  uploaded_at timestamptz DEFAULT now(),
  UNIQUE (application_id, doc_type, version)
);
CREATE INDEX ON documents (sha256);

CREATE TABLE document_pages (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  document_id uuid NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
  page_no int NOT NULL,
  image_path text NOT NULL,
  width int, height int, dpi int,
  phash bigint NOT NULL,
  UNIQUE (document_id, page_no)
);
CREATE INDEX ON document_pages (phash);

CREATE TABLE extractions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  document_id uuid NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
  field_name text NOT NULL,
  value_text text,
  value_norm text,
  bbox jsonb,
  ocr_conf numeric(4,3),
  method text NOT NULL,
  UNIQUE (document_id, field_name)
);

CREATE TABLE rules (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  code text UNIQUE NOT NULL,
  doc_type doc_type,
  rule_type text NOT NULL,
  params jsonb NOT NULL DEFAULT '{}',
  severity severity NOT NULL,
  citation text,
  citation_verified boolean NOT NULL DEFAULT false,
  active boolean NOT NULL DEFAULT true
);

CREATE TABLE findings (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  document_id uuid NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
  rule_id uuid REFERENCES rules(id),
  module text NOT NULL,
  code text NOT NULL,
  class finding_class NOT NULL,
  severity severity NOT NULL,
  score numeric(4,3),
  confidence text,
  page_no int,
  bbox jsonb,
  message text NOT NULL,
  evidence jsonb,
  evidence_path text,
  created_at timestamptz DEFAULT now()
);
CREATE INDEX ON findings (document_id, severity);

CREATE TABLE duplicate_matches (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  document_id uuid NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
  matched_document_id uuid NOT NULL REFERENCES documents(id),
  match_kind text NOT NULL,
  distance int,
  created_at timestamptz DEFAULT now()
);

CREATE TABLE review_decisions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  document_id uuid NOT NULL REFERENCES documents(id),
  reviewer_id uuid NOT NULL REFERENCES users(id),
  decision review_status NOT NULL,
  note text,
  overrides_verdict boolean NOT NULL DEFAULT false,
  created_at timestamptz DEFAULT now()
);

CREATE TABLE jobs (
  id bigserial PRIMARY KEY,
  document_id uuid NOT NULL REFERENCES documents(id),
  state text NOT NULL DEFAULT 'queued',
  stage text,
  attempts int NOT NULL DEFAULT 0,
  locked_at timestamptz,
  error text,
  created_at timestamptz DEFAULT now()
);
CREATE INDEX ON jobs (state, created_at);

CREATE TABLE eval_runs (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  dataset_name text NOT NULL,
  split text NOT NULL,
  git_sha text,
  metrics jsonb NOT NULL,
  created_at timestamptz DEFAULT now()
);

CREATE TABLE audit_log (
  id bigserial PRIMARY KEY,
  actor_id uuid,
  action text NOT NULL,
  entity text NOT NULL,
  entity_id text,
  payload jsonb,
  created_at timestamptz DEFAULT now()
);
```

## 3. Notes

- **bbox JSON shape:** page, x, y, w, h in page-pixel coordinates at the stored raster size.
- **Hamming lookup on phash:** compare with `bit_count((a # b)::bit(64))` and a threshold of 6. Verify it behaves as expected on your Postgres version before relying on it.
- **Audit log:** revoke UPDATE and DELETE on audit_log for the application role.
- **Duplicate matches** only reference documents from other institutions. Enforce this in the query, not only in the UI.
- **Job claiming:** `SELECT ... FROM jobs WHERE state='queued' ORDER BY created_at FOR UPDATE SKIP LOCKED LIMIT 1`.
- **Row scoping:** every institution-role query must filter through applications.institution_id.
- **Versioning:** a resubmission inserts a new documents row with version + 1; old rows and their findings stay.
- **Seed data needed:** 3 users (one per role), 3 to 5 institutions, rules for the 4 document types with citation_verified = false.

## 4. Seed rules (illustrative; verify values against the real APH)

| code | doc_type | rule_type | params (summary) | severity |
|---|---|---|---|---|
| FIRE_NOC_EXPIRED | FIRE_NOC | date_not_expired | expiry_date vs cycle_start | high |
| ARCH_AREA_MISMATCH | ARCHITECT_CERT | numeric_tolerance | built_up_area vs form, tolerance 0.02 | high |
| DEED_SURVEY_MISSING | LAND_DEED | field_present | survey_number | medium |
| PLOT_AREA_CROSS | LAND_DEED, ARCHITECT_CERT | cross_doc_equal | plot_area | high |
| DEED_REUSED | LAND_DEED | duplicate_across_institutions | phash distance 6 or lower, or survey+village key | critical |
