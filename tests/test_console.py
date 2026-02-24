from clipy.console import print_error, print_info, print_success, print_warning


def test_print_success_outputs_to_stdout(capsys):
    print_success("it worked")
    captured = capsys.readouterr()
    assert "it worked" in captured.out


def test_print_error_outputs_to_stderr(capsys):
    print_error("something broke")
    captured = capsys.readouterr()
    assert "something broke" in captured.err


def test_print_info_outputs_to_stdout(capsys):
    print_info("for your info")
    captured = capsys.readouterr()
    assert "for your info" in captured.out


def test_print_warning_outputs_to_stderr(capsys):
    print_warning("heads up")
    captured = capsys.readouterr()
    assert "heads up" in captured.err
