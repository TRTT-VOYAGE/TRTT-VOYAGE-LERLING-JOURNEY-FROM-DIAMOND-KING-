# Diamond King Master Franchise — SaaS Architecture Blueprint

**Project:** DR-TRTT-OPS-001  
**Human founder and product owner:** Abu Taher (Diamond Raja)  
**AI collaborator:** Diamond King (ChatGPT)  
**Document status:** Proposed architecture for review; not implemented or security-approved.

## 1. Architecture objective

Build one coherent product that connects three distinct experiences:

1. **Learning Universe** — structured learning paths, lessons, exercises, milestones, reflections, and evidence.
2. **Idea Universe** — owner-originated ideas, hypotheses, relationships, experiments, prototypes, and validation history.
3. **SaaS Universe** — projects, decisions, tasks, knowledge, collaboration, and visual workspaces.

The long-term Master Franchise ambition adds a controlled way for approved operators to run separately branded workspaces using shared platform capabilities. It does not mean franchise rights, territories, contracts, or commercial terms currently exist.

## 2. Product boundaries

| Layer | Responsibility | Must not imply |
|---|---|---|
| Public Learning Journey | Public lessons, curated chapters, examples, and visual exploration | Private workspace access |
| Personal Workspace | One person's private learning, ideas, and projects | Multi-user isolation before it is built |
| Team Workspace | Invited members, roles, shared projects, audit trail | Cross-tenant visibility |
| Partner / Franchise Workspace | Later, independently administered branded tenant | Automatic franchise rights or legal approval |
| Platform Control Plane | Platform configuration, tenant lifecycle, abuse/security controls | Routine access to private customer content |

Public content and private workspace records must use separate publication and access paths.

## 3. Logical system architecture

```mermaid
flowchart TB
  U[Web and Mobile Users] --> UI[Responsive Visual Workspace]
  UI --> AUTH[Identity and Session Layer]
  AUTH --> API[Application API]
  API --> POLICY[Authorization and Tenant Boundary]
  POLICY --> CORE[Core Domain Services]
  CORE --> DB[(Tenant-scoped Data Store)]
  CORE --> FILES[Private File and Evidence Storage]
  CORE --> SEARCH[Search and Knowledge Index]
  CORE --> AI[AI Provider Gateway]
  CORE --> AUDIT[Append-only Activity Events]
  CONTROL[Platform Control Plane] --> POLICY
  CONTROL --> TENANTS[Tenant and Brand Configuration]
  TENANTS --> CORE
  PUBLISH[Explicit Publication Workflow] --> PUBLIC[Public Learning and Shared Pages]
```

This is a logical design, not a deployed architecture. The final hosting, database, authentication, storage, and AI providers must be selected after cost, privacy, portability, and security review.

## 4. Core domain model

| Entity | Key fields | Purpose |
|---|---|---|
| Tenant | id, tenant_type, name, status, created_at | Isolation boundary for a person, team, or approved partner |
| Workspace | id, tenant_id, name, visibility | User-facing working area |
| Membership | tenant_id, user_id, role, status | Explicit user access |
| Project | id, workspace_id, title, status, owner_id | Bounded initiative |
| LearningEntry | id, workspace_id, author_type, content, status, source_id | Lesson, correction, exercise, reflection |
| Idea | id, workspace_id, originator_id, stage, hypothesis | Idea provenance and lifecycle |
| IdeaRelation | from_idea_id, to_idea_id, relation_type | Idea graph connections |
| Decision | id, project_id, owner_id, rationale, status | Choice and its reasoning |
| Evidence | id, parent_type, parent_id, uri, verification_state | Source and proof attached to a record |
| Task | id, project_id, assignee_id, due_at, status | Action tracking |
| Milestone | id, project_id, target_date, evidence_id, status | Verifiable progress |
| ActivityEvent | id, tenant_id, actor_id, action, entity_ref, occurred_at | Audit and history |
| Publication | id, source_ref, audience, approved_by, published_at | Controlled sharing |
| BrandProfile | tenant_id, brand_name, theme_tokens, domain_state | Tenant-level branding configuration |
| PartnerAgreement | tenant_id, agreement_ref, status, effective_dates | Future legal/commercial record; only after legal review |

Every tenant-owned record must carry or resolve to exactly one tenant boundary. Cross-tenant relations are prohibited unless a future, explicitly designed sharing mechanism authorizes them.

## 5. Tenant and franchise hierarchy

Proposed hierarchy:

- **Platform:** operates the software and platform-wide safety controls.
- **Partner operator tenant:** a separately administered organization, if a legally reviewed partner model is approved.
- **Workspace:** a private working area inside one tenant.
- **Project:** a bounded workstream inside one workspace.

A partner operator may manage its own members, brand settings, and projects. It must not read another operator's records or platform-private records. Platform support access, if ever required, must be time-bound, justified, logged, and narrowly scoped.

Franchise-specific capabilities remain disabled until legal structure, territory definitions, brand licensing, support obligations, fees, termination, data portability, and dispute handling have been reviewed and approved.

## 6. Roles and authorization

Initial role vocabulary:

- **Platform administrator:** platform configuration and operational controls; no routine browsing of private content.
- **Tenant owner:** controls tenant membership, settings, exports, and deletion requests.
- **Workspace administrator:** manages one workspace and its invitations.
- **Editor:** creates and updates permitted records.
- **Contributor:** adds assigned work and evidence.
- **Viewer:** read-only access to explicitly shared records.
- **Public visitor:** sees only records deliberately published as public.

Authorization must be enforced server-side for every read, write, search, export, file request, and background job. Hiding a button in the browser is not access control. Default access is deny; grants are explicit and scoped.

## 7. AI collaboration boundary

All AI calls must pass through a provider adapter rather than being embedded throughout the application.

Required controls:

- The user explicitly chooses which record or selected text may be sent to an AI provider.
- Private workspace content is never sent by background sync without informed authorization.
- Provider, model, timestamp, request purpose, and output provenance are recorded where appropriate.
- AI output is marked as a suggestion until a human reviews it.
- Users can reject, edit, or delete AI suggestions.
- Secrets and credentials are excluded from prompts and logs.
- Provider terms, retention, data location, and free-tier limits are reviewed before activation.
- No automatic access to private ChatGPT conversations or ChatGPT Memory is assumed.

## 8. Visual experience architecture

The interface should make the product feel like an explorable universe while keeping real work usable:

- **Universe Navigator:** switch between Learning, Ideas, and SaaS.
- **Idea Atlas:** accessible graph with list/table alternative, filters, and detail drawer.
- **Learning Constellation:** paths, prerequisites, milestones, and evidence.
- **Project Timeline:** decisions, tasks, milestones, and events in chronological order.
- **Knowledge Map:** connected records with source and author details.
- **Command Center:** priorities, recent activity, risks, and status.
- **Prototype Gallery:** previews labeled as concept, prototype, beta, or production only when evidence supports the label.

Visualizations must have keyboard access, visible focus, text alternatives, reduced-motion support, and a mobile-friendly list view. Illustrative sample data must be visibly labeled.

## 9. Security, privacy, and data lifecycle

Before real-user beta:

1. Complete a threat model and data-flow inventory.
2. Enforce tenant isolation and server-side authorization.
3. Define secure authentication, session expiry, and account recovery.
4. Encrypt traffic and use provider-supported encryption at rest.
5. Keep secrets in managed secret storage; never commit them.
6. Validate uploads, file access, and export authorization.
7. Add rate limits, abuse controls, backups, restore tests, and incident procedures.
8. Define retention, correction, export, deletion, and account closure.
9. Test authorization boundaries, including attempts to access another tenant's IDs.
10. Obtain independent security and privacy review before production launch.

No security certification or compliance status is claimed by this document.

## 10. API and integration boundaries

Proposed application API groups:

- `/auth` — identity and sessions.
- `/tenants` and `/memberships` — tenant administration.
- `/workspaces` and `/projects` — workspace and project lifecycle.
- `/learning` — lessons, paths, exercises, and milestones.
- `/ideas` — idea records, graph edges, experiments, and stages.
- `/decisions`, `/tasks`, and `/evidence` — execution records.
- `/search` — tenant-scoped retrieval.
- `/exports` — authorized Markdown and JSON exports.
- `/publications` — explicit approval and publication.
- `/ai` — user-triggered AI assistance through the provider gateway.
- `/audit` — authorized activity history.

These are proposed route groups, not existing endpoints. External integrations must be opt-in, least-privilege, revocable, and documented.

## 11. Free-first delivery strategy

- Start with local development, static prototypes, sample data, and automated tests.
- Select free-tier infrastructure only after checking current quotas, commercial-use terms, backup/export options, and data-processing terms.
- Avoid hard dependency on one database, AI provider, or design platform.
- Do not use paid trials or silently fall back to paid APIs.
- Treat free-tier availability and limits as changeable; verify them before each implementation decision.
- Keep a documented cost ceiling and require owner approval before any paid commitment.

## 12. Delivery stages and exit gates

| Stage | Deliverable | Exit evidence |
|---|---|---|
| A — Product foundation | Approved user segment, use cases, and domain model | Owner-reviewed specification and discovery evidence |
| B — Experience prototype | Clickable flows for all three universes using sample data | Usability feedback and accessibility checks |
| C — Single-user MVP | Manual capture, search, evidence, status, export | Working tests for core flows and data integrity |
| D — Team beta | Invitations, roles, tenant isolation, audit events | Authorization tests and consenting beta users |
| E — SaaS readiness | Backups, monitoring, retention, incident response | Security/privacy review and operational runbook |
| F — Partner pilot | Brand configuration and partner administration | Legal/commercial approval and isolated pilot evidence |
| G — Franchise expansion | Repeatable onboarding, support, reporting, licensing | Validated economics, contracts, governance, and owner approval |

No stage is complete because a document exists. Each gate requires working evidence.

## 13. First MVP recommendation

Begin with a single-user workspace that supports:

1. Create a project.
2. Capture an idea with originator and lifecycle stage.
3. Add a learning entry or decision.
4. Attach a source/evidence link and verification state.
5. Connect two ideas with a typed relationship.
6. Search and filter records.
7. View a timeline and a graph/list alternative.
8. Export the workspace to Markdown and JSON.

Do not begin with billing, franchise contracts, multi-tenant partner administration, automatic chat ingestion, or unrestricted AI agents. Those features increase risk before the core user value is proven.

## 14. Decisions still required

- Confirm the first target user and first high-value workflow.
- Approve the MVP record types and lifecycle states.
- Choose the implementation stack after a free-tier and privacy comparison.
- Decide whether the first MVP is local-first or hosted single-user.
- Review brand and partner/franchise legal requirements before any commercial offer.

**Current truth:** this blueprint is a proposal for implementation and review. It does not mean the backend, API, database, authentication, AI gateway, tenant isolation, billing, production service, or franchise operations exist today.
