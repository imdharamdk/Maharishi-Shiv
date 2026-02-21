# Android + School Dashboard Delivery Plan

## 1) Recommended Stack and Why

### Primary recommendation: **Flutter + Firebase + Spring Boot (modular backend)**

I recommend Flutter for the client applications and a modular backend API (Spring Boot) because this project has two very different user groups (parents and school staff) and will need sustained feature expansion.

- **Flutter advantages (long-term):**
  - Single codebase for Android app now, with iOS/Web reuse later.
  - Fast UI iteration for brand-heavy storefront screens.
  - Strong support for accessibility and responsive layouts.
- **Spring Boot backend advantages:**
  - Clear domain modularization (commerce, academics, attendance, payments).
  - Easy integration with payment providers and school ERP systems.
  - Excellent observability/security ecosystem for production.
- **Firebase services (selectively):**
  - FCM push notifications.
  - Crashlytics for reliability.
  - Optional Firebase Auth if we don’t use custom SSO.

> Alternative choices:
> - **Kotlin + Jetpack Compose** is the best option if Android-only forever.
> - **React Native** is fine, but Flutter generally gives tighter visual consistency and cleaner architecture for mixed consumer/admin apps.

## 2) Solution Architecture (Scalable from day one)

### Client apps
- **Parent app (Android first):**
  - Storefront (uniforms, books, tickets)
  - Cart + checkout
  - Fee payment center
  - Order history, receipts, payment status
- **Staff dashboard:**
  - Recommended as **responsive web admin panel** in same repo (`/admin-web`), because:
    - Faster rollout for desktop-heavy school workflows.
    - Better data-entry productivity for attendance/grades.
    - Easier role-based controls for school admins.

### Backend modules
- `auth-service`: RBAC, JWT/refresh tokens, MFA-ready
- `commerce-service`: catalog, cart, orders, inventory hooks
- `payments-service`: card/wallet/bank transfer orchestration, webhooks, reconciliation
- `school-service`: students/classes/sections, attendance, grades
- `notifications-service`: SMS/email/push
- `reporting-service`: exports and basic analytics

### Data storage
- PostgreSQL (transactional core)
- Redis (sessions/caching/queue support)
- Object storage for invoices/report cards/doc uploads

### Security baseline
- Role-based access (Parent, Teacher, Admin, Finance)
- Audit logs for attendance/grade edits
- Encrypted secrets management
- Payment tokenization and PCI-safe patterns (no raw card storage)

## 3) Required Features Coverage

## Parent storefront + fee flow
- Product browsing by category: uniforms, books, event tickets
- Product details, stock state, cart, coupon-ready pricing engine
- Checkout supports:
  - **Credit/Debit card**
  - **Mobile wallet**
  - **Bank transfer**
- Fee-payment center:
  - Student fee ledger by term/month
  - Outstanding + partial payment support
  - Instant receipt generation

## Staff dashboard modules (MVP)
- **Attendance module:**
  - Daily mark by class/section
  - Bulk mark + quick corrections
  - Late/absent reason notes
  - Export CSV/PDF
- **Grades module:**
  - Enter marks per subject/exam
  - Gradebook view with filters
  - Locked publishing workflow
  - Parent-visible report snapshots

## 4) Payment Gateway Integration Plan

To support all three methods reliably, I propose one orchestrator with provider abstraction:

- **Stripe** (cards + wallets where available)
- **Razorpay/Paystack/Flutterwave** (region dependent for wallet + bank transfer rails)
- Webhook-driven status updates for:
  - success
  - pending
  - failed
  - reversed/refunded

### Test credential delivery
For handover we provide:
- Sandbox keys in `.env.example` (never real secrets in repo)
- Test cards/wallet IDs/bank transfer references in deployment guide
- QA checklist for each payment state (happy/failed/retry/webhook delay)

## 5) Navigation and UX principles

- Bottom navigation for parent app: Home / Shop / Fees / Orders / Profile
- Clear role switch/entry points for staff vs parent
- “Large target” controls and reduced cognitive load for low-tech users
- Error states with plain language and recovery actions
- Accessibility: contrast-safe theme, scalable text, screen-reader labels

## 6) Delivery Milestones and Demo Gates

## Milestone 1 — Foundation (Week 1–2)
- Monorepo setup
- Auth + RBAC
- Base UI kit and navigation shell
- CI/CD pipelines + lint + test harness

**Demo:** login flows and role-based navigation.

## Milestone 2 — Commerce MVP (Week 3–4)
- Catalog/cart/checkout scaffolding
- Order management
- Basic admin product management

**Demo:** end-to-end purchase with mocked payments.

## Milestone 3 — School Dashboard MVP (Week 5–6)
- Attendance module complete
- Grades entry + review complete
- Parent report visibility

**Demo:** staff marks attendance/grades, parent sees updates.

## Milestone 4 — Real Payments + Hardening (Week 7–8)
- Card/wallet/bank integrations in sandbox
- Webhooks, reconciliation, receipts
- Security review + load test + bug fixes

**Demo:** full transaction matrix with test credentials.

## Milestone 5 — UAT + Production Release (Week 9)
- APK signing and release candidate
- Deployment documentation and user manuals
- Admin training session + final handover

## 7) Deliverables Mapping to Your Request

1. **Production-ready Android APK + source code**
   - Signed release APK
   - Full repo with environment templates
2. **Admin dashboard with attendance + grades functional**
   - Web dashboard in same codebase
3. **Integrated payment methods (card/wallet/bank transfer)**
   - End-to-end sandbox flows + webhook handling + test data
4. **Deployment guide + user manuals (parents/staff)**
   - Step-by-step docs for ops and users

## 8) Repository Structure (proposed)

```text
/apps
  /parent-mobile      # Flutter Android-first app
  /admin-web          # Staff dashboard
/services
  /api-gateway
  /auth-service
  /commerce-service
  /payments-service
  /school-service
/packages
  /ui-kit
  /domain-models
/docs
  /deployment
  /user-manual-parent
  /user-manual-staff
  /qa-test-cases
```

## 9) Definition of Done (quality bar)

- Unit + integration tests for core domains
- API contract tests
- Payment webhook replay tests
- Role/permission penetration checks
- Crash-free session and performance targets agreed in advance

## 10) What I need from you next

- Wireframes and brand assets
- Preferred geography/payment providers
- School policy rules (grading scales, attendance statuses, fee structures)
- Hosting preference (AWS/GCP/Azure/Firebase)

Once you confirm this approach, implementation can begin with milestone-based demos and testing windows exactly as requested.
