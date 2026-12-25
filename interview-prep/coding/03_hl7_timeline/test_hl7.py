import pytest


@pytest.fixture
def m(load):
    return load(__file__, "hl7")


def adt(control_id, event, when, mrn="KV100234", unit="4W", sep="\r"):
    """Build a synthetic ADT message. Fictional facility and patient."""
    segments = [
        f"MSH|^~\\&|EHR|KESTREL|BEDBOARD|KESTREL|{when}||ADT^{event}^ADT_A01|{control_id}|P|2.5.1",
        f"EVN|{event}|{when}",
        f"PID|1||{mrn}^^^KVH^MR~AC778120^^^KVH^AN||TESTPATIENT^ALEX||19800101|U",
        f"PV1|1|I|{unit}^412^B^KESTREL||||1234567890^DOC^PAT",
    ]
    return sep.join(segments)


# Stage 1: parse fields


def test_stage1_msh_fields_are_offset_by_one(m):
    msg = m.parse_message(adt("MSG001", "A01", "202701040830"))
    assert m.field(msg, "MSH-1") == "|"
    assert m.field(msg, "MSH-2") == "^~\\&"
    assert m.field(msg, "MSH-9") == "ADT^A01^ADT_A01"
    assert m.field(msg, "MSH-9.2") == "A01"
    assert m.field(msg, "MSH-10") == "MSG001"


def test_stage1_other_segments(m):
    msg = m.parse_message(adt("MSG001", "A01", "202701040830"))
    assert m.field(msg, "EVN-2") == "202701040830"
    assert m.field(msg, "PV1-3") == "4W^412^B^KESTREL"
    assert m.field(msg, "PV1-3.2") == "412"


def test_stage1_repeated_field_returns_first_repetition(m):
    msg = m.parse_message(adt("MSG001", "A01", "202701040830"))
    assert m.field(msg, "PID-3.1") == "KV100234"


def test_stage1_missing_values_are_empty(m):
    msg = m.parse_message(adt("MSG001", "A01", "202701040830"))
    assert m.field(msg, "PV1-50") == ""
    assert m.field(msg, "PV1-3.9") == ""
    assert m.field(msg, "OBX-5") == ""


def test_stage1_accepts_newline_separators(m):
    msg = m.parse_message(adt("MSG001", "A01", "202701040830", sep="\n"))
    assert m.field(msg, "EVN-2") == "202701040830"


# Stage 2: stays from admit, transfer and discharge


def test_stage2_one_stay(m):
    stays = m.build_stays(
        [
            adt("1", "A01", "202701040830", unit="ED"),
            adt("2", "A02", "202701041200", unit="4W"),
            adt("3", "A03", "202701061015", unit="4W"),
        ]
    )
    assert stays == {
        "KV100234": [
            {
                "admitted": "202701040830",
                "discharged": "202701061015",
                "locations": ["ED", "4W"],
            }
        ]
    }


def test_stage2_open_stay_and_two_patients(m):
    stays = m.build_stays(
        [
            adt("1", "A01", "202701040830", mrn="KV1"),
            adt("2", "A01", "202701040900", mrn="KV2", unit="ICU"),
            adt("3", "A03", "202701050900", mrn="KV2", unit="ICU"),
        ]
    )
    assert stays["KV1"] == [
        {"admitted": "202701040830", "discharged": None, "locations": ["4W"]}
    ]
    assert stays["KV2"][0]["discharged"] == "202701050900"


def test_stage2_two_stays_for_one_patient(m):
    stays = m.build_stays(
        [
            adt("1", "A01", "202701010800"),
            adt("2", "A03", "202701030800"),
            adt("3", "A01", "202701200800", unit="ICU"),
        ]
    )
    assert [s["admitted"] for s in stays["KV100234"]] == [
        "202701010800",
        "202701200800",
    ]


# Stage 3: duplicates and out-of-order arrival


def test_stage3_duplicate_control_ids_are_ignored(m):
    stays = m.build_stays(
        [
            adt("1", "A01", "202701040830", unit="ED"),
            adt("2", "A02", "202701041200", unit="4W"),
            adt("2", "A02", "202701041200", unit="4W"),
        ]
    )
    assert stays["KV100234"][0]["locations"] == ["ED", "4W"]


def test_stage3_sorts_by_event_time(m):
    stays = m.build_stays(
        [
            adt("3", "A03", "202701061015"),
            adt("1", "A01", "202701040830", unit="ED"),
            adt("2", "A02", "202701041200", unit="4W"),
        ]
    )
    assert stays["KV100234"] == [
        {
            "admitted": "202701040830",
            "discharged": "202701061015",
            "locations": ["ED", "4W"],
        }
    ]


def test_stage3_timestamps_of_different_precision(m):
    stays = m.build_stays(
        [
            adt("2", "A02", "20270104120000", unit="4W"),
            adt("1", "A01", "202701040830", unit="ED"),
        ]
    )
    assert stays["KV100234"][0]["locations"] == ["ED", "4W"]


# Stage 4: cancellations


def test_stage4_cancel_admit_removes_the_open_stay(m):
    stays = m.build_stays(
        [
            adt("1", "A01", "202701040830"),
            adt("2", "A11", "202701040845"),
        ]
    )
    assert stays.get("KV100234", []) == []


def test_stage4_cancel_discharge_reopens_the_stay(m):
    stays = m.build_stays(
        [
            adt("1", "A01", "202701040830"),
            adt("2", "A03", "202701050900"),
            adt("3", "A13", "202701050930"),
            adt("4", "A02", "202701051000", unit="ICU"),
        ]
    )
    assert stays["KV100234"] == [
        {"admitted": "202701040830", "discharged": None, "locations": ["4W", "ICU"]}
    ]
