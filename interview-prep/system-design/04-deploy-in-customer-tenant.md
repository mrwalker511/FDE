# Drill 4: Claude inside a hospital's cloud tenant

*Part of the [system design drills](README.md)* · 45 minutes · Customer: [Kestrel Valley Health](../../discovery/mock-customer/README.md) (fictional)

Resembles the reported Anthropic solution design prompt on security and compliance for a regulated customer. This is the drill where the course's healthcare material should show most.

## The prompt

> Kestrel signed off on the prior auth packet prep assistant. Now you have to get it running on real patient data. Their Director of Information Security, Priya, has said: "Show me exactly where PHI goes, and I'll tell you if I can approve it." Design the deployment and walk her through it.

## Answers to clarifying questions

| If you ask | The interviewer says |
|---|---|
| Where can it run? | Kestrel's existing cloud tenant. Their BAA with the cloud provider covers its managed model service. |
| How long is security review? | A build in the tenant on approved services needs an architecture review, about three to four weeks. A new outside vendor review took 13 weeks last time. |
| Where does the data come from? | A nightly extract from the EHR reporting database: orders, notes, and machine-read text of scanned outside records. |
| Who uses it? | Twelve people on the prior auth team, signing in with Kestrel's single sign-on. |
| What are Priya's requirements? | SSO, managed identities for services, audit logs to their security monitoring, no PHI in third-party logging or monitoring tools, outbound traffic only to approved endpoints. |
| Can your company's engineers see real data? | Only after your company's BAA is signed and accounts are issued through Kestrel's identity system. No Kestrel data on vendor laptops. |
| Restricted records? | Substance use treatment notes under 42 CFR Part 2 must be excluded. Behavioral health notes are restricted. |
| What went wrong last time? | The 2025 portal bot ran on a shared service account with a password in a script. It became an audit finding. |

## Worked answer

### 1. Restate

The job isn't "deploy a model." It's to pass Priya's architecture review in three to four weeks instead of 13, by using only services already covered by Kestrel's BAA, and to show her a data flow she can check line by line.

### 2. The data flow

```mermaid
flowchart LR
  subgraph Kestrel["Kestrel cloud tenant (BAA in place)"]
    X["Nightly extract job"] --> F["Filter: drop flagged notes (Part 2, behavioral health)"]
    F --> ST[("Encrypted storage: orders and allowed notes")]
    ST --> W["Packet prep worker (managed identity)"]
    W --> MS["Managed model service (in tenant, under BAA)"]
    W --> DB[("Packets and citations")]
    DB --> UI["Review screen (SSO)"]
    W --> LOG["Audit logs to Kestrel security monitoring"]
  end
  RDB["EHR reporting database"] --> X
  UI --> U["Prior auth team"]
```

Walk Priya through each arrow: what data moves, who or what can read it, how it's encrypted, where it's logged.

### 3. The decisions she cares about

| Concern | Decision | Why |
|---|---|---|
| Where PHI goes | Only inside the tenant: storage, the worker, the managed model service | Keeps the review an architecture review, not a vendor review |
| Restricted records | Filter at extract time, before anything is stored or read by a model | The model never sees what it must not see; easier to prove than a filter inside a prompt |
| Minimum necessary | Extract only notes and fields the criteria need, for patients with a pending imaging order | Janet's requirement, and it shrinks the blast radius |
| Identity | SSO for people; a managed identity for the worker; no shared accounts, no passwords in code | Directly answers last year's audit finding |
| Logging | App logs carry IDs, not note text; audit events go to Kestrel's monitoring; no third-party observability with PHI | Priya's rule; and debugging still works from IDs |
| Outbound traffic | Only to the managed model service endpoint and Kestrel's own services | Nothing can leak to the public internet by mistake |
| Our engineers | Build and test on synthetic data until our BAA is signed; then work only through Kestrel-issued accounts in the tenant | No PHI on vendor laptops |
| Data retention | Packets kept as long as Kestrel's record policy says; working files deleted after each run | Fewer copies of PHI |
| Model provider retention | Confirm in writing what the managed service stores and for how long, and avoid features that keep request data longer than the normal path unless they're covered | Some API features keep data for days, so check each one before using it |

### 4. What I'd hand Priya

1. The diagram above, with every service named.
2. A table of every service, whether it's covered by the BAA, and who has access.
3. The list of identities and their permissions.
4. A sample audit log entry.
5. The test that proves flagged notes are dropped: a synthetic Part 2 note goes in and never appears in storage or a prompt.

### 5. Evals and checks specific to deployment

- **A data-boundary test in CI:** synthetic flagged notes must never reach storage. Fails the build if they do.
- **Logging test:** run a synthetic packet and scan every log line for note text. Zero allowed.
- **Smoke eval on real data:** once allowed, run the held-out eval set inside the tenant and compare to synthetic scores before the pilot.

### 6. Failure modes

| Failure | Mitigation |
|---|---|
| A developer adds a log line with note text | The logging test in CI blocks it |
| The extract includes a flagged note type nobody listed | Filter on the confidentiality flag itself, not a list of note types, and alert on any new note type |
| The managed model service has an outage | Packets queue and retry; specialists work the old way; the review screen says so |
| Credentials leak | There are none to leak; managed identities only |
| Scope creep to "just let us export a sample to test faster" | Say no, and offer synthetic data that matches the real distribution |

### 7. Week 1 and timeline

File the architecture review request on day 1 with the diagram, because it's three to four weeks on the critical path. Build on synthetic data meanwhile. Real data only after the review passes and our BAA is signed.

## Follow-ups the interviewer adds

1. **"Priya asks whether the model provider trains on Kestrel's data."** Say what the contract and the managed service's terms say, in writing, not from memory, and offer to get the cloud provider's account team on a call. Never guess on this question.
2. **"The data science team wants to use a hosted notebook tool outside the tenant to debug."** No PHI there. Offer a notebook environment inside the tenant, or synthetic data outside it.
3. **"Kestrel wants to add a second hospital that's on a different EHR."** The pipeline is the same from storage onward; only the extract changes. Its data owner and data governance are new conversations, so start them now.

## Common mistakes

- Drawing the model in the middle and forgetting the data's path.
- "We'll be HIPAA compliant" with no specifics.
- Filtering restricted records in the prompt instead of before storage.
- Logging prompts and responses to a third-party tool by default.

Score yourself with the [rubric](README.md#rubric). The [risks and data access checklist](../../discovery/risks-and-data-access.md) has the full list of healthcare questions behind this drill.

## Read more

- [Claude docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing), as an example of a feature with its own retention period (batch results are kept for 29 days)
