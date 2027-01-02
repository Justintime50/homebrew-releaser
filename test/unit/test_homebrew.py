import subprocess  # nosec B404
from unittest.mock import call, patch

import pytest

from homebrew_releaser.constants import HOMEBREW_OWNER, HOMEBREW_TAP
from homebrew_releaser.homebrew import (
    get_homebrew_repository,
    get_homebrew_version,
    setup_homebrew_tap,
    update_python_resources,
)


@patch("shutil.which", return_value="/usr/local/bin/brew")
@patch("subprocess.check_output", return_value="")
def test_update_python_resources(mock_subprocess, mock_which):
    FORMULA_PATH = "/homebrew-formulas/Formula"
    formula_name = "test-formula.rb"

    update_python_resources(FORMULA_PATH, formula_name)

    assert mock_subprocess.call_args_list == [
        call(
            ["/usr/local/bin/brew", "developer", "on"],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=300,
        ),
        call(
            [
                "/usr/local/bin/brew",
                "update-python-resources",
                "--install-dependencies",
                f"{HOMEBREW_OWNER}/{HOMEBREW_TAP}/test-formula",
            ],
            cwd=FORMULA_PATH,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=300,
        ),
    ]


@patch("shutil.which", return_value="/usr/local/bin/brew")
@patch(
    "subprocess.check_output",
    side_effect=subprocess.CalledProcessError(cmd="subprocess.check_output", returncode=1),
)
def test_update_python_resources_error(mock_subprocess, mock_which):
    FORMULA_PATH = "/homebrew-formulas/Formula"
    formula_name = "test-formula.rb"

    with pytest.raises(SystemExit):
        update_python_resources(FORMULA_PATH, formula_name)

    mock_subprocess.assert_called_once_with(
        ["/usr/local/bin/brew", "developer", "on"],
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
    )


@patch("shutil.which", return_value="/usr/local/bin/brew")
@patch(
    "subprocess.check_output",
    side_effect=subprocess.CalledProcessError(cmd="subprocess.check_output", returncode=1),
)
def test_setup_homebrew_tap_error(mock_subprocess, mock_which):
    with pytest.raises(SystemExit):
        setup_homebrew_tap("owner", "tap")

    mock_subprocess.assert_called_once_with(
        ["/usr/local/bin/brew", "tap", "owner/tap"],
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
    )


@patch("shutil.which", return_value="/usr/local/bin/brew")
@patch(
    "subprocess.check_output",
    side_effect=subprocess.CalledProcessError(cmd="subprocess.check_output", returncode=1),
)
def test_get_homebrew_version_error(mock_subprocess, mock_which):
    with pytest.raises(SystemExit):
        get_homebrew_version()

    mock_subprocess.assert_called_once_with(
        ["/usr/local/bin/brew", "--version"],
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
    )


@patch("shutil.which", return_value="/opt/homebrew/bin/brew")
@patch("subprocess.check_output", return_value="/opt/homebrew\n")
def test_get_homebrew_repository(mock_subprocess, mock_which):
    repository = get_homebrew_repository()

    assert repository == "/opt/homebrew"
    mock_subprocess.assert_called_once_with(
        ["/opt/homebrew/bin/brew", "--repository"],
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
    )


@patch("shutil.which", return_value="/usr/local/bin/brew")
@patch(
    "subprocess.check_output",
    side_effect=subprocess.CalledProcessError(cmd="subprocess.check_output", returncode=1),
)
def test_get_homebrew_repository_error(mock_subprocess, mock_which):
    with pytest.raises(SystemExit):
        get_homebrew_repository()

    mock_subprocess.assert_called_once_with(
        ["/usr/local/bin/brew", "--repository"],
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
    )
