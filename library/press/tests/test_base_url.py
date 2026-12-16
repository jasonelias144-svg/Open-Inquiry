import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from unittest import mock
import pipeline.build as b
def test_base_url_default():
    import contextlib, io
    assert b.make_parser().parse_args(["x.txt"]).base_url is None
    err = io.StringIO()
    with contextlib.redirect_stderr(err): assert b.resolve_base_url(None, {}) == b.DEFAULT_BASE_URL
    assert "WARNING" in err.getvalue() and "example.invalid" in err.getvalue()   # R2b
def test_base_url_override():
    assert b.make_parser().parse_args(["x.txt", "--base-url", "https://s.org/b"]).base_url == "https://s.org/b"
def test_base_url_reaches_companion_env():
    calls = []
    with mock.patch.object(b, "ship_companion", lambda *a: None): _reach(calls)
def _reach(calls):
    with mock.patch.object(b, "run", lambda cmd, **kw: calls.append((cmd, kw))):
        b.run_companion(pathlib.Path("/c"), pathlib.Path("/o"), pathlib.Path("/t.txt"), b.DEFAULT_BASE_URL)
    assert [pathlib.Path(c[1]).name for c, _ in calls] == ["build_index.py", "build_companion.py"]
    for _, kw in calls: assert kw["env"]["BASE_URL"] == "https://example.invalid/living-codex" and "PATH" in kw["env"]
    calls.clear()
    with mock.patch.object(b, "run", lambda cmd, **kw: calls.append((cmd, kw))):
        b.run_companion(pathlib.Path("/c"), pathlib.Path("/o"), pathlib.Path("/t.txt"), "https://s.org/b/")
    assert all(kw["env"]["BASE_URL"] == "https://s.org/b" for _, kw in calls)

def _rejects(v):
    try: b.validate_base_url(v)
    except ValueError: return True
    return False
def test_base_url_valid_values():
    assert b.validate_base_url("https://s.org/b/") == "https://s.org/b"
    assert b.validate_base_url("http://localhost:8000") == "http://localhost:8000"
    assert b.validate_base_url(None) is None
def test_base_url_rejects_bad_values():
    for v in ("", "   ", "/", "ftp://s.org", "s.org/b", "https://", "javascript:alert(1)", "https://s.org/a b",
              42, 4.2, True, [], {}, b"https://s.org"):
        assert _rejects(v), v
def test_base_url_cli_rejects_bad_values():
    import contextlib, io
    for v in ("", "ftp://s.org", "not a url"):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            try: b.make_parser().parse_args(["x.txt", "--base-url", v]); assert False, v
            except SystemExit as e: assert e.code == 2
        assert "base_url must be" in err.getvalue(), err.getvalue()
def test_base_url_cli_normalizes_trailing_slash():
    assert b.make_parser().parse_args(["x.txt", "--base-url", "https://s.org/b/"]).base_url == "https://s.org/b"

# --- Re-QC 3: R2 / R2a / R2b / R3a ---
import os, tempfile, json
def test_resolve_order():
    assert b.resolve_base_url("https://cli.test/a", {"BASE_URL": ""}) == "https://cli.test/a"
    assert b.resolve_base_url(None, {"BASE_URL": "https://env.test/lc/"}) == "https://env.test/lc"
    assert b.resolve_base_url("https://same.test/x", {"BASE_URL": "https://same.test/x/"}) == "https://same.test/x"
def test_resolve_conflict_fails():
    try: b.resolve_base_url("https://cli.test/a", {"BASE_URL": "https://env.test/a"}); assert False
    except ValueError as e: assert "disagree" in str(e)
def test_resolve_rejects_bad_env():
    try: b.resolve_base_url(None, {"BASE_URL": "ftp://x"}); assert False
    except ValueError: pass
def test_r3a_query_fragment_rejected():
    for v in ("https://x.test/lc?q=1", "https://x.test/lc#f", "https://x.test/lc?q=1#f", "https://x.test/lc?"):
        assert _rejects(v), v
def test_env_reaches_companion_env():
    with mock.patch.dict(os.environ, {"BASE_URL": "https://stale.test"}):
        assert b.companion_env("https://new.test/lc")["BASE_URL"] == "https://new.test/lc"

def _od(md=None):
    d = pathlib.Path(tempfile.mkdtemp())
    if md is not None: (d / "companion.md").write_text(md)
    return d
def test_ship_copies_fresh_into_out():
    comp, od = _od("[a](https://h.test/lc/ch/ch-001.html#ch-001)\n"), _od("STALE")
    calls = []
    with mock.patch.object(b, "run", lambda cmd, **kw: calls.append(cmd)):
        b.run_companion(comp, od, pathlib.Path("/t.txt"), "https://h.test/lc")
    assert (od / "companion.md").read_text() == (comp / "companion.md").read_text()
def test_ship_keeps_out_written_by_companion():
    comp, od = _od("OLD REPO COPY"), _od()
    def fake(cmd, **kw):
        if pathlib.Path(cmd[1]).name == "build_companion.py": (od / "companion.md").write_text("FROM OUT")
    with mock.patch.object(b, "run", fake): b.run_companion(comp, od, pathlib.Path("/t.txt"), "https://h.test/lc")
    assert (od / "companion.md").read_text() == "FROM OUT"
def test_ship_fails_if_nothing_generated():
    comp, od = _od(), _od("STALE")
    with mock.patch.object(b, "run", lambda cmd, **kw: None):
        try: b.run_companion(comp, od, pathlib.Path("/t.txt"), "https://h.test/lc"); assert False
        except SystemExit: pass
    assert not (od / "companion.md").exists()
def test_host_check_ok():
    od = _od("| 1 | [A](https://h.test/lc/ch/ch-001.html#ch-001) |\n- [B](https://h.test/lc/ch/ch-002.html#ch-002-s01)\n")
    assert b.check_shipped_companion(od, "https://h.test/lc") == []
def test_host_check_wrong_host():
    od = _od("[A](https://h.test/lc/ch/ch-001.html#x)\n[B](https://other.test/lc/ch/ch-001.html#x)\n")
    assert any("other.test" in x for x in b.check_shipped_companion(od, "https://h.test/lc"))
def test_host_check_prefix_not_substring():
    od = _od("[A](https://h.test/lcx/ch/ch-001.html#x)\n")
    assert b.check_shipped_companion(od, "https://h.test/lc")
def test_host_check_placeholder_and_html():
    assert b.check_shipped_companion(_od("[A](https://reader.invalid/books/lc/ch/ch-001.html#x)\n"), "https://h.test/lc")
    assert b.check_shipped_companion(_od("[A](https://h.test/lc/html/ch-001.html#x)\n"), "https://h.test/lc")
    assert b.check_shipped_companion(_od("no links here\n"), "https://h.test/lc")
def test_skip_companion_ships_nothing():
    # static check of the book.json section: companion entry only when do_comp; otherwise od/companion.md removed
    src = (pathlib.Path(b.__file__)).read_text()
    assert 'if do_comp: add("companion", od / "companion.md")' in src
    assert 'else: (od / "companion.md").unlink(missing_ok=True)' in src
    assert '("companion", "companion.md")' not in src   # no copy from repo companion/

def test_provisional_book_json_before_companion():
    src = pathlib.Path(b.__file__).read_text()
    i, j = src.index('"provisional": True'), src.index("run_companion(comp, od, txt, a.base_url)")
    assert i < j and src.index("shutil.rmtree(od)") < i   # fresh od, then provisional base_url, then companion

# --- Re-QC 4 R2b: --require-base-url ---
def _req_fails(cli, env):
    try: b.resolve_base_url(cli, env, require=True); return False
    except ValueError as e: assert "--require-base-url" in str(e); return True
def test_require_base_url_fails():
    assert _req_fails(None, {})
    assert _req_fails(None, {"BASE_URL": ""})
    assert _req_fails(b.DEFAULT_BASE_URL, {})
    assert _req_fails(None, {"BASE_URL": b.DEFAULT_BASE_URL + "/"})
def test_require_base_url_passes_with_real_url():
    assert b.resolve_base_url("https://s.org/b", {}, require=True) == "https://s.org/b"
    assert b.resolve_base_url(None, {"BASE_URL": "https://e.org/b"}, require=True) == "https://e.org/b"
def test_require_base_url_off_warns_only():
    import contextlib, io
    err = io.StringIO()
    with contextlib.redirect_stderr(err): assert b.resolve_base_url(None, {}) == b.DEFAULT_BASE_URL
    assert "WARNING" in err.getvalue()
    assert b.resolve_base_url(b.DEFAULT_BASE_URL, {}) == b.DEFAULT_BASE_URL
def test_require_base_url_cli_exit():
    import subprocess
    env = {k: v for k, v in os.environ.items() if k != "BASE_URL"}
    bp = str(pathlib.Path(b.__file__))
    r = subprocess.run([sys.executable, bp, "/nonexistent.txt", "--require-base-url"], capture_output=True, text=True, env=env)
    assert r.returncode != 0 and "--require-base-url" in r.stderr, r.stderr
    r = subprocess.run([sys.executable, bp, "/nonexistent.txt", "--require-base-url", "--base-url", b.DEFAULT_BASE_URL], capture_output=True, text=True, env=env)
    assert r.returncode != 0 and "placeholder" in r.stderr, r.stderr
    assert b.make_parser().parse_args(["x.txt"]).require_base_url is False

def test_index_vol_never_in_book_json():
    for n in ("index-vol-1.typ", "index-vol-12.typ"): assert b.BUILD_ONLY.fullmatch(n)
    for n in ("index.json", "companion.md", "book-index.html"): assert not b.BUILD_ONLY.fullmatch(n)
    bj = pathlib.Path(b.__file__).parents[1] / "out/living-codex/book.json"
    if bj.exists():
        assert not [f for f in json.loads(bj.read_text()).get("files", []) if "index-vol" in f["path"]]

# --- Re-QC 5 ---
def test_n5_1_skip_companion_no_index():
    od = _od(); (od / "index-vol-1.typ").write_text("x")
    assert b.pdf_index_for(od, 1, False) is None
def test_n5_1_uses_out_index_not_repo():
    od = _od(); (od / "index-vol-1.typ").write_text("FRESH")
    assert b.pdf_index_for(od, 1, True) == od / "index-vol-1.typ"
    try: b.pdf_index_for(od, 2, True); assert False   # missing in out/ -> fail, no fallback
    except SystemExit: pass
def test_n5_1_stale_repo_marker_never_used():
    import shutil
    root = pathlib.Path(tempfile.mkdtemp()); shutil.copytree(pathlib.Path(b.__file__).parent, root / "pipeline")
    (root / "companion").mkdir(); (root / "companion/index-vol-1.typ").write_text("QCSTALEMARKER")
    od = _od(); (od / "index-vol-1.typ").write_text("FRESH")
    import importlib.util
    spec = importlib.util.spec_from_file_location("bcopy", root / "pipeline/build.py"); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert m.ROOT == root
    assert m.pdf_index_for(od, 1, True).read_text() == "FRESH"
    assert m.pdf_index_for(od, 1, False) is None
    od2 = _od()
    try: m.pdf_index_for(od2, 1, True); assert False
    except SystemExit: pass
    src = pathlib.Path(b.__file__).read_text()
    assert 'companion/index-vol' not in src.replace('"companion/index-vol"', '')   # no repo index path in build.py
def test_n5_2_invalid_hosts_rejected_with_flag():
    for u in ("https://EXAMPLE.INVALID/living-codex", "http://example.invalid/living-codex", "https://example.invalid/other",
              "https://example.invalid", "https://sub.example.invalid/lc", "https://reader.invalid/books/living-codex",
              "https://invalid/x", "https://Reader.Invalid./x", "https://x.invalid:8443/lc"):
        assert _req_fails(u, {}), u
        assert _req_fails(None, {"BASE_URL": u}), u
def test_n5_2_valid_hosts_and_no_flag():
    for u in ("https://real.test/lc", "https://invalid.example.com/lc", "https://notinvalid.org/x"):
        assert b.resolve_base_url(u, {}, require=True) == u
    import contextlib, io
    with contextlib.redirect_stderr(io.StringIO()):
        assert b.resolve_base_url("https://EXAMPLE.INVALID/lc", {}) == "https://EXAMPLE.INVALID/lc"   # no flag: allowed
def test_n5_2_case_sensitive_match_unchanged():
    try: b.resolve_base_url("https://ENV.test/lc", {"BASE_URL": "https://env.test/lc"}); assert False
    except ValueError as e: assert "disagree" in str(e)

def test_empty_title_slug_cannot_select_output_root():
    from tempfile import TemporaryDirectory
    from pathlib import Path
    from types import SimpleNamespace
    from pipeline.build import meta_for

    with TemporaryDirectory() as scratch:
        book = Path(scratch) / "book.txt"
        try:
            meta_for(book, [(1, "!!!")], SimpleNamespace(version=None))
        except SystemExit as exc:
            assert "Book id" in str(exc)
        else:
            raise AssertionError("An empty slug must fail before output cleanup")
