def test_psycopg2_import():
    import psycopg2

    assert psycopg2.__version__
