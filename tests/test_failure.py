import os
from ingestion.etl_runner import run_etl


def test_etl_failure_and_recovery():
    # Inject failure
    os.environ["FAIL_ETL"] = "true"

    failed = False
    try:
        run_etl()
    except RuntimeError:
        failed = True

    assert failed, "ETL should fail when FAIL_ETL=true"

    # Recover
    os.environ["FAIL_ETL"] = "false"
    run_etl()  # should succeed
