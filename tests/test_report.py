from statistical_explorer.utils.report import generate_report


def test_report_has_seven_pages(tmp_path):
    out = generate_report(tmp_path / "report.pdf")
    data = out.read_bytes()
    assert data.startswith(b"%PDF")
    assert data.count(b"/Type /Page\n") + data.count(b"/Type /Page ") + data.count(b"/Type /Page>") >= 7
