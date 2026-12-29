# STFinalLab – EduLend

Kiểm thử web mượn thiết bị EduLend: unit, API, UI (Playwright + POM, Selenium), 12/12 requirement.
Sinh viên: Mai Nguyen Ngoc Duy – 21110275.

## Chạy (Windows)

    py -m venv .venv
    .venv\Scripts\activate.bat
    python -m pip install -r requirements.txt
    python -m playwright install chromium
    copy .env.example .env
    python -m utils.report local

Cần cài Google Chrome cho Selenium. Tắt `python -m app.server` trước khi chạy test.
Coverage: `python -m pytest tests/unit --cov=app.rules --cov-report=term-missing`. Mutant: `python -m utils.mutants` (chạy trên bản đã sửa).

## Thư mục
`docs/` test plan, thiết kế test, test case, defect report, dashboard v1 và v2 · `tests/` · `pages/` Page Object · `.github/workflows/tests.yml`.
