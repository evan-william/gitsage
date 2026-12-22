import subprocess

from app.services.status_service import _parse_porcelain, get_status, stage_file


def test_unicode_file_can_be_staged_from_status(tmp_path):
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    name = "café notes.txt"
    (tmp_path / name).write_text("Draft", encoding="utf-8")

    repo_path = str(tmp_path)
    status = get_status(repo_path)
    assert [file.path for file in status.untracked] == [name]

    stage_file(status.untracked[0].path, repo_path)
    assert [file.path for file in get_status(repo_path).staged] == [name]


def test_original_rename_path_is_not_a_second_status_record():
    files = _parse_porcelain("R  new name\0?? original name\0 M next file\0")
    assert [(file.path, file.index_status, file.work_status) for file in files] == [
        ("new name", "R", " "),
        ("next file", " ", "M"),
    ]
