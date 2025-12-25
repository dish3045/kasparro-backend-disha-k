import unittest
from ingestion.etl_runner import run_etl

class TestETL(unittest.TestCase):
    def test_etl_runs_successfully(self):
        """
        ETL should run without raising an exception
        in normal (non-failure) mode.
        """
        run_etl()

