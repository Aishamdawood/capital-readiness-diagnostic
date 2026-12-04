import json

from capready.cli import main


def test_template_then_assess(tmp_path, capsys):
    path = tmp_path / "a.json"
    assert main(["template", "--out", str(path)]) == 0
    capsys.readouterr()
    assert main(["assess", "--input", str(path)]) == 0
    assert "Verdict" in capsys.readouterr().out
    assert main(["assess", "--input", str(path), "--format", "json"]) == 0
    assert "overall_index" in json.loads(capsys.readouterr().out)


def test_sample_assessment_is_not_ready(capsys):
    assert main(["assess", "--input", "data/sample_assessment.json", "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["verdict"] == "Not ready"
