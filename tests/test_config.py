from clipy.config import load_config


def test_load_config_returns_empty_dict_when_no_file(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    result = load_config()
    assert result == {}


def test_load_config_reads_toml(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    config_dir = tmp_path / "clipy"
    config_dir.mkdir()
    (config_dir / "config.toml").write_text("[clipy]\ndebug = true\n")

    result = load_config()
    assert result == {"clipy": {"debug": True}}


def test_load_config_uses_default_home_when_xdg_not_set(tmp_path, monkeypatch):
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))
    result = load_config()
    assert result == {}


def test_load_config_respects_xdg_config_home(tmp_path, monkeypatch):
    custom_xdg = tmp_path / "custom_config"
    custom_xdg.mkdir()
    monkeypatch.setenv("XDG_CONFIG_HOME", str(custom_xdg))

    clipy_dir = custom_xdg / "clipy"
    clipy_dir.mkdir()
    (clipy_dir / "config.toml").write_text('[app]\nkey = "value"\n')

    result = load_config()
    assert result["app"]["key"] == "value"
