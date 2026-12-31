import kanri


def test_add_list_done(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(kanri, "TASKS", tmp_path / "data" / "tasks.txt")
    assert kanri.main(["add", "buy milk"]) == 0
    assert kanri.main(["done", "1"]) == 0
    assert kanri.main(["list"]) == 0
    assert "[x] buy milk" in capsys.readouterr().out


def test_done_unknown_task(tmp_path, monkeypatch):
    monkeypatch.setattr(kanri, "TASKS", tmp_path / "data" / "tasks.txt")
    assert kanri.main(["done", "9"]) == 1
