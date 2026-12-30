from forseti_preview.cli import main


def test_verify_exit_codes(capsys):
    ok = main(["verify", "--cite", "12 Demo App. 345", "--quote",
               "a party must take reasonable steps to limit its losses"])
    assert ok == 0 and "AUTHORITY STATUS: VERIFIED" in capsys.readouterr().out
    fuzzy = main(["verify", "--cite", "12 Demo App. 345", "--quote",
                  "a party should take reasonable steps to limit losses"])
    assert fuzzy == 2


def test_courts_and_bad_jurisdiction(capsys):
    assert main(["courts"]) == 0
    assert "demo-state" in capsys.readouterr().out
    assert main(["research", "anything", "--jur", "atlantis"]) == 1
