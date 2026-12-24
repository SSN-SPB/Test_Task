# Defect Severity and Priority in Software Testing

## 1. Overview

**Severity** describes the impact a defect has on the system, business functionality, data, or users.

**Priority** describes how urgently the defect should be fixed and the order in which it should be addressed.

In short:

- **Severity = How serious is the defect?**
- **Priority = How soon should we fix it?**

Severity is usually assessed by QA together with technical and product stakeholders. Priority is typically agreed by the Product Owner, project manager, development lead, and QA, considering business needs, release plans, risks, and available resources.

Severity and priority are related, but they are not the same. A high-severity defect is often high priority, but this is not always true.

> Severity and priority levels, definitions, and ownership vary between organizations. The scales below are a common example, not a universal standard.

## 2. Typical Severity Levels

| Severity | Meaning | Example |
|---|---|---|
| **Critical / Blocker (S1)** | A critical system or business function is unavailable; major data loss, corruption, or a severe security risk may occur. No reasonable workaround exists. | Payment processing is unavailable for all customers; production data is corrupted. |
| **Major / High (S2)** | Important functionality is broken or produces incorrect results, significantly affecting users or business. A workaround may be difficult or incomplete. | Customers cannot submit orders, but can still browse the catalog. |
| **Medium (S3)** | A non-critical feature is malfunctioning, or a defect affects a limited workflow or group of users. A practical workaround exists. | A report export fails, but users can view and copy the report data. |
| **Minor / Low (S4)** | A small functional issue with limited impact, or a cosmetic defect that does not materially prevent use. | A minor layout issue or typo on a page. |

Severity should be evaluated using factors such as:

- Scope of impact: one user, a group of users, or all users.
- Business and functional impact.
- Data integrity, data loss, or incorrect processing.
- Security, privacy, and compliance implications.
- Availability of a workaround.
- Whether the defect blocks testing, operations, or a critical business workflow.

## 3. Typical Priority Levels

| Priority | Meaning | Typical response |
|---|---|---|
| **P1 – Urgent / Critical** | Needs immediate attention; may block a release or cause serious business impact. | Fix or mitigate immediately; escalate and consider stopping release. |
| **P2 – High** | Should be fixed soon, usually within the current release or sprint, depending on the agreed plan. | Schedule promptly and monitor closely. |
| **P3 – Normal / Medium** | Should be fixed, but can be planned among other work. | Add to backlog or schedule for a planned iteration. |
| **P4 – Low** | Low urgency; can be deferred if resources or release scope require it. | Fix when convenient or as part of maintenance/polish work. |

Priority depends on business urgency, customer impact, release timing, contractual commitments, risk, available workarounds, and dependencies—not only technical severity.

## 4. Severity and Priority Are Independent Dimensions

| Example | Possible Severity | Possible Priority | Why |
|---|---|---|---|
| Production payment service is down for all customers | Critical | P1 | Severe impact and immediate business urgency. |
| A serious defect affects a rarely used feature, with a safe workaround and no near-term release dependency | Major | P3 | Significant impact, but limited immediate urgency. |
| A company logo is wrong on the homepage before a major public launch | Minor | P1 or P2 | Technically small defect, but highly visible and time-sensitive. |
| A typo appears on an internal, rarely used page | Minor | P4 | Low impact and low urgency. |

These are illustrative examples. The actual classification should follow the project's defect-management policy.

## 5. Practical Assessment Workflow

When reporting a defect, QA can:

1. Describe the actual result and expected result clearly.
2. Identify the affected functionality, users, environment, and reproducibility.
3. Assess impact: business workflow, data, security, availability, and scope.
4. Identify any workaround and its limitations.
5. Recommend a severity based on impact.
6. Provide evidence: steps to reproduce, logs, screenshots, API response, and relevant test data.
7. Discuss priority with the responsible product and engineering stakeholders, considering release urgency and business context.
8. Reassess severity or priority if new information changes the impact or urgency.

QA should provide evidence and a reasoned recommendation. The final priority is generally a cross-functional decision rather than a purely technical classification.

## 6. Important Notes

- A defect's severity should reflect its impact, not how difficult it is to fix.
- Priority should reflect urgency and business need, not simply the number of users affected.
- A defect can have high severity but lower priority if it is isolated, not currently exposed, and safely mitigated.
- A defect can have low severity but high priority when it is highly visible, release-blocking by business agreement, or time-sensitive.
- Severity and priority may change as the product, risk, workaround, or release context changes.
- A defect that blocks testing or release may be assigned high priority even if its direct end-user impact is not yet known.

## 7. Example Defect Report

**Title:** Checkout returns success but the order is not created

- **Environment:** Staging, build/version, browser or API client details
- **Steps to reproduce:** Provide concise, repeatable steps
- **Expected result:** Order is created and receives a valid unique ID; related payment and inventory state is consistent
- **Actual result:** API returns a success response, but no order record is created
- **Impact:** Customer may believe the order was accepted; downstream processing and data consistency may be affected
- **Workaround:** None confirmed
- **Suggested severity:** Major or Critical, depending on scope and whether this affects all checkout attempts or causes data/financial harm
- **Suggested priority:** P1 if it blocks a release or affects active business; otherwise agree urgency based on scope, risk, and release context
- **Evidence:** Request/response, correlation or order ID, timestamps, logs, and relevant database checks

## 8. Interview Summary

A concise interview answer:

“Severity measures the impact of a defect on functionality, users, business, or data, while priority measures how urgently it should be fixed. QA usually evaluates and explains the impact, and priority is agreed with Product and Engineering based on business urgency, release plans, risks, and workarounds. They are related but independent: for example, a cosmetic defect on a launch-critical page may have low severity but high priority, while a serious defect in a rarely used feature may have high severity but lower immediate priority.”
