def fetch_third_source(session, cursor=None):
    if cursor is None:
        raise RuntimeError("Injected ETL failure")
    return [], None
