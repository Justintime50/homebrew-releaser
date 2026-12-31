import shutil
import subprocess  # nosec B404
from unittest.mock import patch

import pytest

from homebrew_releaser.constants import HOMEBREW_OWNER, HOMEBREW_TAP
from homebrew_releaser.homebrew import (
    get_homebrew_repository,
    get_homebrew_version,
    setup_homebrew_tap,
    update_python_resources,
)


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

    brew_path = shutil.which("brew")
    mock_subprocess.assert_called_once_with(
        (
            f"brew developer on && cd {FORMULA_PATH} && {brew_path} update-python-resources "
            f"--install-dependencies {HOMEBREW_OWNER}/{HOMEBREW_TAP}/test-formula"
        ),
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
        shell=True,
    )


@patch("shutil.which", return_value="/usr/local/bin/brew")
@patch(
    "subprocess.check_output",
    side_effect=subprocess.CalledProcessError(cmd="subprocess.check_output", returncode=1),
)
def test_setup_homebrew_tap_error(mock_subprocess, mock_which):
    with pytest.raises(SystemExit):
        setup_homebrew_tap("owner", "tap")

    brew_path = shutil.which("brew")
    mock_subprocess.assert_called_once_with(
        f"{brew_path} tap owner/tap",
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
        shell=True,
    )


@patch("shutil.which", return_value="/usr/local/bin/brew")
@patch(
    "subprocess.check_output",
    side_effect=subprocess.CalledProcessError(cmd="subprocess.check_output", returncode=1),
)
def test_get_homebrew_version_error(mock_subprocess, mock_which):
    with pytest.raises(SystemExit):
        get_homebrew_version()

    brew_path = shutil.which("brew")
    mock_subprocess.assert_called_once_with(
        f"{brew_path} --version",
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
        shell=True,
    )


@patch("shutil.which", return_value="/opt/homebrew/bin/brew")
@patch("subprocess.check_output", return_value="/opt/homebrew\n")
def test_get_homebrew_repository(mock_subprocess, mock_which):
    repository = get_homebrew_repository()

    assert repository == "/opt/homebrew"
    mock_subprocess.assert_called_once_with(
        "/opt/homebrew/bin/brew --repository",
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
        shell=True,
    )


@patch("shutil.which", return_value="/usr/local/bin/brew")
@patch(
    "subprocess.check_output",
    side_effect=subprocess.CalledProcessError(cmd="subprocess.check_output", returncode=1),
)
def test_get_homebrew_repository_error(mock_subprocess, mock_which):
    with pytest.raises(SystemExit):
        get_homebrew_repository()

    brew_path = shutil.which("brew")
    mock_subprocess.assert_called_once_with(
        f"{brew_path} --repository",
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
        shell=True,
    )
