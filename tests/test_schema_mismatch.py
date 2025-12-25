from ingestion.quirky_csv_source import fetch_quirky_csv_data


def test_schema_mismatch_handled(monkeypatch):
    # Mock CSV reader behavior
    def fake_reader(*args, **kwargs):
        return [
            {
                "identifier": "10",
                "full_name": "Test User",
                "val": "999"
            }
        ]

    import ingestion.quirky_csv_source as src

    monkeypatch.setattr(src, "open", lambda *a, **k: None)
    monkeypatch.setattr(src, "csv", type(
        "csv",
        (),
        {"DictReader": lambda *_: fake_reader()}
    ))

    records, _ = fetch_quirky_csv_data()

    assert len(records) == 1
    assert records[0]["id"] == "10"
    assert records[0]["name"] == "Test User"
    assert records[0]["value"] == 999
