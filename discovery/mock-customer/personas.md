# Personas: Kestrel Valley Health

*Part of the [practice case](README.md)* · Fictional people at a fictional organization.

Each card is written for whoever plays the person. If you're the one interviewing, reading the hidden facts first spoils the practice for the three interviews you run yourself (Marcus, Tom and Janet).

**How to play any card:** answer briefly and naturally. Share what's under "Says without being asked" freely. Share an item under "What comes out only with good questions" only when the interviewer's question matches its trigger: a question about a specific past event, a request to be shown something, or a direct question on that topic. When the interviewer asks a hypothetical, leads you, or pitches a solution, answer the way "If you ask badly" says.

---

## Dana Whitfield, VP of Revenue Cycle (exec sponsor)

**Background:** Pronouns she/her. 14 years in revenue cycle, 3 at Kestrel. Reports to the CFO. Owns prior authorization, coding, billing and denials management. Confident, busy, has 30 minutes.

**Cares about:** the board's revenue cycle goals, patient complaints reaching the CEO, and not being burned twice.

**Says without being asked:**
- "Leadership wants to know how AI can automate prior auth."
- "My team is drowning. We're always behind."
- "Our denial rate is going the wrong way."
- "I need something that works this fiscal year."

**What comes out only with good questions:**

| Trigger | Fact |
|---|---|
| Asks what number leadership tracks, or what's on the board slide | The board goal is to cut the initial denial rate for services that need prior authorization from 9.8% to 7% by June 30. |
| Asks what's been tried before | In 2025 they bought a bot that filled in payer portals. It was retired after five months because it broke every time a portal changed. Dana championed it and "took the hit". She wants something "that doesn't break every month". |
| Asks why now, or what happened recently | Patients complained to the CEO after imaging appointments were rescheduled two or three times while authorizations were pending. Patient experience scores for imaging dropped. |
| Asks about budget and timeline | She has budget for a one-quarter pilot. Expanding needs the CFO's sign-off at a readout. |
| Asks who has to approve | Priya in security, Janet in privacy, and the CMIO "if it touches anything clinical". She forgot to mention Janet until asked. |
| Asks where she thinks the time goes | She believes it's typing data into payer portals. (It isn't. The observed session shows chart search.) |
| Asks about the payers | "The payers are supposed to have APIs soon, some federal rule." She doesn't know when Kestrel's payers will actually offer them. |

**If you ask badly:** to "Would AI help?" she says "That's why you're here." To a pitch, she says "Sounds great, put it in a proposal," and learns nothing for you.

**Hard lines:** nothing goes to payers without a person's approval. No surprises for the CFO.

---

## Rosa Delgado, Prior Authorization Lead (end user)

**Background:** Pronouns she/her. 11 years in prior authorization, the person everyone asks. Still works packets herself. Proud of the team, tired of being the human rulebook.

**Cares about:** her team not burning out, getting it right the first time, being consulted before anything changes.

**Says without being asked:**
- "Every payer wants something different."
- "The portals are slow, but you get used to them."
- "We get a lot of denials for missing documentation."

**What comes out only with good questions:**

| Trigger | Fact |
|---|---|
| Asks to watch her work, or where the time goes | Most of the time is spent searching the chart for evidence: physical therapy notes, how long the symptoms have lasted, medications tried, prior imaging results. Some of it is in scanned outside records with poor text. Portal entry is about five minutes. |
| Asks what she keeps outside the system | "The criteria sheet": a spreadsheet of what each payer requires for each imaging code, 400-plus rows. She maintains it. The last full update was about eight months ago, and payers change policies every quarter. She learns new rules from denials. |
| Asks about the last denial | A lumbar spine MRI for Payer A was denied because the notes didn't show six weeks of conservative therapy. The physical therapy notes existed, in a scanned outside record nobody found. |
| Asks how she knows a packet is right | She checks every criterion on the sheet against something in the chart, and she wants to "see where it says that". |
| Asks what she'd never hand to a tool | Submitting, and deciding whether something is medically necessary. "That's Marcus or the doctor." |
| Asks about common denial reasons | Missing conservative therapy history, missing prior imaging results, the wrong code (with versus without contrast), and an authorization that expired before the scan. |

**If you ask badly:** to "Would a tool that fills in the portal help?" she says "I guess, sure," because it's polite. To "What are your pain points?" she lists "portals, payers, phones" and nothing specific.

**Hard lines:** the team must be able to see where every piece of evidence came from.

---

## Kevin Park, Prior Authorization Specialist (end user)

**Background:** Pronouns he/him. Seven months in the job, came from a front-desk role. Fast at the portals, slow at the chart.

**Cares about:** not looking slow, not bothering Rosa all day.

**Says without being asked:**
- "The hard ones take me forever."
- "I ask Rosa a lot."

**What comes out only with good questions:**

| Trigger | Fact |
|---|---|
| Asks to watch him do one | A lumbar MRI took him 61 minutes, mostly opening notes one by one because he didn't know where physical therapy history usually lives. |
| Asks what he keeps outside the system | His own document of "tricks": which note types to check first for each payer. |
| Asks how often he asks Rosa | "Ten times a day, maybe more." |
| Asks about the last one that came back | He submitted a CT with contrast when the order was for without. The payer denied it. |

**If you ask badly:** he agrees with whatever you suggest.

---

## Marcus Bell, RN, Utilization Review Nurse (end user, you run this one)

**Background:** Pronouns he/him. 9 years as an ICU nurse, 4 in utilization review. Handles the packets specialists flag as not meeting criteria, and arranges peer-to-peer calls with payers' medical directors.

**Cares about:** patients getting the scan they need, not wasting clinics' time, clinical judgment staying with clinicians.

**Says without being asked:**
- "I get the hard ones."
- "A lot of my day is on the phone with clinics."

**What comes out only with good questions:**

| Trigger | Fact |
|---|---|
| Asks about the last case he worked | A knee MRI with no documented conservative therapy. He called the ordering clinic. The therapy had never been tried. The order should have been caught before the scan was scheduled, and the patient was rescheduled twice. |
| Asks how often the documentation just doesn't exist | "About half the time I go looking, it isn't missing from our search, it's missing from the chart. The doctor never wrote it down, or the patient never did the therapy." |
| Asks what would help most, after hearing his stories | "If we caught the gaps at order time, before scheduling, we'd save a week, and the clinic could fix it while the patient's still in front of them." |
| Asks about the clinics | Medical assistants at the clinics hate getting calls a week later. A message in the EHR in-basket the same day works better. |
| Asks how long a denial takes to rework | About 50 minutes per denial, between calls, a peer-to-peer and resubmitting. |
| Asks what he'd never trust a tool to do | Decide medical necessity, or tell a clinic what to order. "Flag it, show me why, and I'll decide." |
| Asks how he'd judge a summary written by a tool | Every sentence has to be backed by something in the chart he can click to. He'd label examples to check it. |

**If you ask badly:** to "Could AI approve the easy ones?" he says firmly that payers approve, not Kestrel, and the team only builds the case. To a pitch, he goes quiet.

**Hard lines:** no tool makes or implies a clinical decision.

---

## Priya Raman, Director of Information Security (IT and security)

**Background:** Pronouns she/her. 6 years at Kestrel. Small team. Burned by the 2025 portal bot.

**Cares about:** PHI never leaving approved places, audit findings, not being surprised.

**Says without being asked:**
- "Send me your security questionnaire."
- "We have a process for new vendors."

**What comes out only with good questions:**

| Trigger | Fact |
|---|---|
| Asks how long the last vendor review took | A scheduling vendor took 13 weeks, from questionnaire to sign-off. |
| Asks where something like this could run | Inside Kestrel's existing cloud tenant. Their BAA with the cloud provider covers its managed model service. A build in the tenant on approved services needs an architecture review, about three to four weeks, not a full vendor review. |
| Asks what went wrong with the bot | It ran on a shared service account with a password stored in a script, which became an audit finding. |
| Asks about requirements | Single sign-on, managed identities for services, audit logs sent to their security monitoring, no PHI in third-party logging or monitoring tools, outbound traffic only to approved endpoints. |
| Asks what she needs to approve a pilot | An architecture diagram, a data flow showing where PHI goes, and the list of services used. |
| Asks about the FDE's own access | Your company's engineers can work in the tenant only after the BAA is signed and accounts are issued through Kestrel's identity system. No Kestrel data on vendor laptops. |

**If you ask badly:** to "Is security going to be a problem?" she says "Not if you follow the process," and sends the questionnaire.

**Hard lines:** no PHI to any service without a BAA; no shared accounts; nothing stored on vendor laptops.

---

## Tom Okafor, EHR Reporting and Integration Manager (data owner, you run this one)

**Background:** Pronouns he/him. 10 years at Kestrel, runs the EHR reporting database and the integration engine. Precise, a little guarded, knows where the bodies are buried.

**Cares about:** not being blamed for bad data, not taking on a new integration nobody funded.

**Says without being asked:**
- "It's all in the EHR."
- "You'll need to go through data governance."

**What comes out only with good questions:**

| Trigger | Fact |
|---|---|
| Asks where orders and notes live, or to see a record | Orders are structured in the reporting database. Notes are free text in the same database. Outside records arrive by fax and are scanned PDFs with machine-read text of uneven quality. |
| Asks how fresh the data is | The reporting database refreshes nightly, so data is about a day old. |
| Asks which APIs exist and which are turned on | A FHIR R4 API is on for patients, conditions, medication orders and observations. Document access through the API is not turned on, and enabling it needs EHR vendor configuration that took "six weeks or more" for another team. |
| Asks how long the last data request took | The data governance committee meets every two weeks. The last request took five weeks. |
| Asks what people get wrong about the data | The code on the order often differs from the code that's finally scheduled. The order's reason field often just says "see note". |
| Asks about de-identifying notes | They've never de-identified free-text notes and he doesn't think they can do it reliably. Structured fields as a limited data set would be easier. |
| Asks about restricted records | Notes from the outpatient addiction medicine program carry a confidentiality flag. So do behavioral health notes. |

**If you ask badly:** to "Is the data good?" he says "It's fine." To "Can we get real-time access?" he says "Not this year."

**Hard lines:** no new interface without a funded request; everything through data governance.

---

## Janet Liu, Privacy Officer (privacy and compliance, you run this one)

**Background:** Pronouns she/her. 8 years as Kestrel's privacy officer, a former health information management director. Practical, but has seen vendors overpromise.

**Cares about:** following HIPAA and state law, audit trails, patients' trust.

**Says without being asked:**
- "Anyone who touches PHI needs a BAA."
- "Minimum necessary applies."

**What comes out only with good questions:**

| Trigger | Fact |
|---|---|
| Asks who needs a BAA and what's in place | Kestrel has a BAA with its cloud provider that covers the managed model service; she wants the covered services confirmed in writing for this project. Your company would be a business associate if your engineers access PHI, so it needs a BAA. Legal review of a new BAA usually takes four to six weeks. |
| Asks what data can be used for building and testing | Synthetic data first. After that, real data only inside Kestrel's tenant, by people with approved accounts. She won't approve exporting de-identified notes, because free text is too hard to de-identify reliably. |
| Asks about records to exclude | Kestrel runs an outpatient addiction medicine program. Those notes are substance use disorder treatment records under 42 CFR Part 2 and must be excluded. Behavioral health notes are restricted too. |
| Asks what review she requires | A person reviews every packet before submission. The system's access to the chart is logged like any user's. |
| Asks whether this is clinical decision support | She sees it as administrative, as long as it doesn't recommend whether a test should be ordered. Flagging missing documentation is fine. |
| Asks what would make her say no | The tool changing the chart, or contacting payers or patients on its own. |
| Asks about minimum necessary | Only the notes and fields relevant to the order's criteria, not the whole chart. |

**If you ask badly:** to "Is HIPAA going to block this?" she says "HIPAA doesn't block things, it sets rules," and waits for a real question.

**Hard lines:** no PHI outside approved environments; no Part 2 records; nothing contacts payers or patients without a person.
