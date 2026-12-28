# Problem 3: HL7 messages to hospital stays

*Part of the [coding set](../README.md)* · 50 minutes · A healthcare version of the reported multi-stage coding rounds, and good practice for a Palantir-style learning round if you haven't worked with HL7 v2 before.

Hospitals still move a lot of data as HL7 version 2 messages. ADT messages (admit, discharge, transfer) tell other systems when a patient arrives, moves and leaves. The test messages are synthetic: a fictional facility and patient.

Edit `hl7.py`. Run one stage at a time:

```bash
pytest 03_hl7_timeline -k stage1
```

## What you need to know about HL7 v2

A message is a list of segments, one per line (the standard separator is a carriage return, `\r`). Each segment starts with a three-letter name and splits into fields on `|`. A field can split into components on `^` and repeat on `~`. Fields are numbered from 1.

```
MSH|^~\&|EHR|KESTREL|BEDBOARD|KESTREL|202701040830||ADT^A01^ADT_A01|MSG001|P|2.5.1
EVN|A01|202701040830
PID|1||KV100234^^^KVH^MR~AC778120^^^KVH^AN||TESTPATIENT^ALEX||19800101|U
PV1|1|I|4W^412^B^KESTREL||||1234567890^DOC^PAT
```

The fields you'll use:

| Field | Meaning | In the example |
|---|---|---|
| MSH-9.2 | Trigger event | `A01` |
| MSH-10 | Message control ID, unique per message | `MSG001` |
| EVN-2 | Recorded date/time: when the event was recorded. This problem uses it as the event time; real feeds may also send EVN-6, when the event actually occurred | `202701040830` |
| PID-3.1 | Patient identifier (first repetition) | `KV100234` |
| PV1-3.1 | Unit the patient is in | `4W` |

The classic trap: in MSH, the field separator itself is MSH-1, and the encoding characters `^~\&` are MSH-2. So when you split MSH on `|`, the numbering is off by one compared with every other segment.

## Stage 1: read fields (15 minutes)

- `parse_message(raw)` splits a message into segments and fields. Accept `\r`, `\n` or `\r\n` between segments.
- `field(message, "SEG-n")` returns field n of the first segment with that name, and `field(message, "SEG-n.c")` returns component c. Repeated fields return the first repetition (except MSH-2, which contains `~` as data).
- A missing segment, field or component returns `""`.

## Stage 2: build stays (15 minutes)

`build_stays(messages)` returns, for each patient identifier, a list of stays in order. A stay is `{"admitted": EVN-2, "discharged": EVN-2 or None, "locations": [units in order]}`.

- `A01` (admit) starts a stay at PV1-3.1.
- `A02` (transfer) adds PV1-3.1 to the open stay's locations.
- `A03` (discharge) closes the open stay.

## Stage 3: the real feed is messy (10 minutes)

- Messages can arrive twice. Ignore any message whose MSH-10 you've already seen.
- Messages can arrive out of order. Process them in order of EVN-2. Timestamps can have different precision (`202701040830` and `20270104120000`), so compare them fairly.

## Stage 4: cancellations (10 minutes)

- `A11` cancels an admit: remove the open stay.
- `A13` cancels a discharge: reopen the most recent stay.
- Leave out patients who end up with no stays.

## What the interviewer is watching

- Did you catch the MSH offset from the docs, or from a failing test, and say so?
- Did you keep parsing and business rules apart, so stages 3 and 4 only touch `build_stays`?
- Did you ask what to do with an event that makes no sense, like a transfer with no open stay? (The reference ignores it. Say what you'd log in production.)
- Did you mention that real feeds also need escape sequences, time zones and other event types?

Reference answer: `../solutions/hl7.py`.
