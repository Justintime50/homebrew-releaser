import os
import subprocess
from unittest.mock import patch

import pytest

from homebrew_releaser.app import (
    _check_required_env_variables,
    _download_archive,
    _setup_logger,
    run_github_action,
)
from homebrew_releaser.constants import (
    GITHUB_BASE_API_URL,
    GITHUB_BASE_URL,
)


@patch("homebrew_releaser.app.SKIP_COMMIT", True)
@patch("homebrew_releaser.app.HOMEBREW_OWNER", "Justintime50")
@patch("homebrew_releaser.app.HOMEBREW_TAP", "123")
@patch("woodchips.get")
@patch("homebrew_releaser.app.get_homebrew_version")
@patch("homebrew_releaser.app.get_homebrew_repository", return_value="/opt/homebrew")
@patch("homebrew_releaser.app.setup_homebrew_tap")
@patch("homebrew_releaser.app.make_formula_folder")
@patch("homebrew_releaser.app.setup_git")
@patch("homebrew_releaser.app.copy_formula_file_to_git")
@patch("homebrew_releaser.app.add_git")
@patch("homebrew_releaser.app.commit_git")
@patch("homebrew_releaser.app.push_git")
@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.generate_formula_data")
@patch("homebrew_releaser.app.calculate_checksum", return_value=("123", "mock-repo"))
@patch("homebrew_releaser.app._download_archive")
@patch("homebrew_releaser.app.make_github_get_request")
@patch("homebrew_releaser.app._check_required_env_variables")
def test_run_github_action_skip_commit(
    mock_check_env_variables,
    mock_make_github_get_request,
    mock_download_archive,
    mock_calculate_checksum,
    mock_generate_formula,
    mock_write_file,
    mock_push_formula,
    mock_commit_formula,
    mock_add_formula,
    mock_copy_formula_file_to_git,
    mock_setup_git,
    mock_make_formula_folder,
    mock_setup_homebrew_tap,
    mock_get_homebrew_repository,
    mock_get_homebrew_version,
    mock_logger,
):
    run_github_action()

    # TODO: Assert these `called_with` eventually
    mock_logger.assert_called()
    mock_get_homebrew_version.assert_called()
    mock_check_env_variables.assert_called_once()
    assert mock_make_github_get_request.call_count == 2
    assert mock_download_archive.call_count == 2
    assert mock_calculate_checksum.call_count == 2
    mock_generate_formula.assert_called_once()
    assert mock_write_file.call_count == 2
    mock_setup_homebrew_tap.assert_called_once()
    mock_make_formula_folder.assert_called_once()
    mock_setup_git.assert_called_once()
    mock_add_formula.assert_called_once()
    mock_commit_formula.assert_called_once()
    mock_push_formula.assert_not_called()


@patch("homebrew_releaser.app.HOMEBREW_TAP", "123")
@patch("homebrew_releaser.app.HOMEBREW_OWNER", "Justintime50")
@patch("homebrew_releaser.app.upload_checksum_file")
@patch("woodchips.get")
@patch("homebrew_releaser.app.get_homebrew_version")
@patch("homebrew_releaser.app.get_homebrew_repository", return_value="/opt/homebrew")
@patch("homebrew_releaser.app.setup_homebrew_tap")
@patch("homebrew_releaser.app.make_formula_folder")
@patch("homebrew_releaser.app.setup_git")
@patch("homebrew_releaser.app.copy_formula_file_to_git")
@patch("homebrew_releaser.app.add_git")
@patch("homebrew_releaser.app.commit_git")
@patch("homebrew_releaser.app.push_git")
@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.generate_formula_data")
@patch("homebrew_releaser.app.calculate_checksum", return_value=("123", "mock-repo"))
@patch("homebrew_releaser.app._download_archive")
@patch("homebrew_releaser.app.make_github_get_request")
@patch("homebrew_releaser.app._check_required_env_variables")
def test_run_github_action(
    mock_check_env_variables,
    mock_make_github_get_request,
    mock_download_archive,
    mock_calculate_checksum,
    mock_generate_formula,
    mock_write_file,
    mock_push_formula,
    mock_commit_formula,
    mock_add_formula,
    mock_copy_formula_file_to_git,
    mock_setup_git,
    mock_make_formula_folder,
    mock_setup_homebrew_tap,
    mock_get_homebrew_repository,
    mock_get_homebrew_version,
    mock_logger,
    mock_upload_checksum_file,
):
    run_github_action()

    # TODO: Assert these `called_with` eventually
    mock_logger.assert_called()
    mock_get_homebrew_version.assert_called()
    mock_check_env_variables.assert_called_once()
    assert mock_make_github_get_request.call_count == 2
    assert mock_download_archive.call_count == 2
    assert mock_calculate_checksum.call_count == 2
    mock_generate_formula.assert_called_once()
    assert mock_write_file.call_count == 2
    mock_setup_homebrew_tap.assert_called_once()
    mock_make_formula_folder.assert_called_once()
    mock_setup_git.assert_called_once()
    mock_copy_formula_file_to_git.assert_called_once()
    mock_add_formula.assert_called_once()
    mock_commit_formula.assert_called_once()
    mock_push_formula.assert_called_once()


@patch.dict(os.environ, {"INPUT_SKIP_COMMIT": "false"})
@patch("homebrew_releaser.app.HOMEBREW_TAP", "123")
@patch("homebrew_releaser.app.HOMEBREW_OWNER", "Justintime50")
@patch("homebrew_releaser.app.update_readme")
@patch("homebrew_releaser.app.upload_checksum_file")
@patch("woodchips.get")
@patch("homebrew_releaser.app.get_homebrew_version")
@patch("homebrew_releaser.app.get_homebrew_repository", return_value="/opt/homebrew")
@patch("homebrew_releaser.app.setup_homebrew_tap")
@patch("homebrew_releaser.app.make_formula_folder")
@patch("homebrew_releaser.app.setup_git")
@patch("homebrew_releaser.app.copy_formula_file_to_git")
@patch("homebrew_releaser.app.add_git")
@patch("homebrew_releaser.app.commit_git")
@patch("homebrew_releaser.app.push_git")
@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.generate_formula_data")
@patch("homebrew_releaser.app.calculate_checksum", return_value=("123", "mock-repo"))
@patch("homebrew_releaser.app._download_archive")
@patch("homebrew_releaser.app.make_github_get_request")
@patch("homebrew_releaser.app._check_required_env_variables")
def test_run_github_action_string_false_config(
    mock_check_env_variables,
    mock_make_github_get_request,
    mock_download_archive,
    mock_calculate_checksum,
    mock_generate_formula,
    mock_write_file,
    mock_push_formula,
    mock_commit_formula,
    mock_add_formula,
    mock_copy_formula_file_to_git,
    mock_setup_git,
    mock_make_formula_folder,
    mock_setup_homebrew_tap,
    mock_get_homebrew_repository,
    mock_get_homebrew_version,
    mock_logger,
    mock_upload_checksum_file,
    mock_update_readme,
):
    run_github_action()

    # Check that string false works by running git operations
    mock_copy_formula_file_to_git.assert_called_once()
    mock_add_formula.assert_called_once()
    mock_commit_formula.assert_called_once()
    mock_push_formula.assert_called_once()

    # Check that we don't update the README with a string false
    mock_update_readme.assert_not_called()


@patch("homebrew_releaser.app.HOMEBREW_TAP", "123")
@patch("homebrew_releaser.app.UPDATE_README_TABLE", True)
@patch("homebrew_releaser.app.update_readme")
@patch("homebrew_releaser.app.upload_checksum_file")
@patch("woodchips.get")
@patch("homebrew_releaser.app.get_homebrew_version")
@patch("homebrew_releaser.app.get_homebrew_repository", return_value="/opt/homebrew")
@patch("homebrew_releaser.app.setup_homebrew_tap")
@patch("homebrew_releaser.app.make_formula_folder")
@patch("homebrew_releaser.app.setup_git")
@patch("homebrew_releaser.app.copy_formula_file_to_git")
@patch("homebrew_releaser.app.add_git")
@patch("homebrew_releaser.app.commit_git")
@patch("homebrew_releaser.app.push_git")
@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.generate_formula_data")
@patch("homebrew_releaser.app.calculate_checksum", return_value=("123", "mock-repo"))
@patch("homebrew_releaser.app._download_archive")
@patch("homebrew_releaser.app.make_github_get_request")
@patch("homebrew_releaser.app._check_required_env_variables")
def test_run_github_action_update_readme(
    mock_check_env_variables,
    mock_make_github_get_request,
    mock_download_archive,
    mock_calculate_checksum,
    mock_generate_formula,
    mock_write_file,
    mock_push_formula,
    mock_commit_formula,
    mock_add_formula,
    mock_copy_formula_file_to_git,
    mock_setup_git,
    mock_make_formula_folder,
    mock_setup_homebrew_tap,
    mock_get_homebrew_repository,
    mock_get_homebrew_version,
    mock_logger,
    mock_upload_checksum_file,
    mock_update_readme,
):
    run_github_action()

    # TODO: Assert these `called_with` eventually
    mock_logger.assert_called()
    mock_get_homebrew_version.assert_called()
    mock_check_env_variables.assert_called_once()
    assert mock_make_github_get_request.call_count == 2
    assert mock_download_archive.call_count == 2
    assert mock_calculate_checksum.call_count == 2
    mock_generate_formula.assert_called_once()
    assert mock_write_file.call_count == 2
    mock_setup_homebrew_tap.assert_called_once()
    mock_make_formula_folder.assert_called_once()
    mock_setup_git.assert_called_once()
    mock_add_formula.assert_called_once()
    mock_commit_formula.assert_called_once()
    mock_push_formula.assert_called_once()
    mock_update_readme.assert_called_once()


@patch("homebrew_releaser.app.HOMEBREW_TAP", "123")
@patch("homebrew_releaser.app.UPDATE_PYTHON_RESOURCES", True)
@patch("homebrew_releaser.app.upload_checksum_file")
@patch("woodchips.get")
@patch("homebrew_releaser.app.get_homebrew_version")
@patch("homebrew_releaser.app.get_homebrew_repository", return_value="/opt/homebrew")
@patch("homebrew_releaser.app.setup_homebrew_tap")
@patch("homebrew_releaser.app.make_formula_folder")
@patch("homebrew_releaser.app.setup_git")
@patch("homebrew_releaser.app.copy_formula_file_to_git")
@patch("homebrew_releaser.app.add_git")
@patch("homebrew_releaser.app.commit_git")
@patch("homebrew_releaser.app.push_git")
@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.generate_formula_data")
@patch("homebrew_releaser.app.calculate_checksum", return_value=("123", "mock-repo"))
@patch("homebrew_releaser.app._download_archive")
@patch("homebrew_releaser.app.make_github_get_request")
@patch("homebrew_releaser.app._check_required_env_variables")
@patch("homebrew_releaser.app.update_python_resources")
def test_run_github_action_update_python_resources(
    mock_update_python_resources,
    mock_check_env_variables,
    mock_make_github_get_request,
    mock_download_archive,
    mock_calculate_checksum,
    mock_generate_formula,
    mock_write_file,
    mock_push_formula,
    mock_commit_formula,
    mock_add_formula,
    mock_copy_formula_file_to_git,
    mock_setup_git,
    mock_make_formula_folder,
    mock_setup_homebrew_tap,
    mock_get_homebrew_repository,
    mock_get_homebrew_version,
    mock_logger,
    mock_upload_checksum_file,
):
    formula_dir = "/opt/homebrew/Library/Taps/123/Formula"
    with patch("homebrew_releaser.app.os.path.isdir", side_effect=lambda path: path == formula_dir):
        run_github_action()

    # TODO: Assert these `called_with` eventually
    mock_logger.assert_called()
    mock_get_homebrew_version.assert_called()
    mock_check_env_variables.assert_called_once()
    assert mock_make_github_get_request.call_count == 2
    assert mock_download_archive.call_count == 2
    assert mock_calculate_checksum.call_count == 2
    mock_generate_formula.assert_called_once()
    assert mock_write_file.call_count == 2
    mock_setup_homebrew_tap.assert_called_once()
    mock_make_formula_folder.assert_called_once()
    mock_setup_git.assert_called_once()
    mock_add_formula.assert_called_once()
    mock_commit_formula.assert_called_once()
    mock_push_formula.assert_called_once()
    mock_update_python_resources.assert_called_once_with(
        formula_dir,
        f"{mock_make_github_get_request.return_value.json.return_value['name']}.rb",
    )
    mock_setup_homebrew_tap.assert_called_once()


@patch("homebrew_releaser.app.HOMEBREW_TAP", "123")
@patch("homebrew_releaser.app.TARGET_DARWIN_AMD64", True)
@patch("homebrew_releaser.app.TARGET_DARWIN_ARM64", True)
@patch("homebrew_releaser.app.TARGET_LINUX_AMD64", True)
@patch("homebrew_releaser.app.TARGET_LINUX_ARM64", True)
@patch("homebrew_releaser.app.upload_checksum_file")
@patch("woodchips.get")
@patch("homebrew_releaser.app.get_homebrew_version")
@patch("homebrew_releaser.app.get_homebrew_repository", return_value="/opt/homebrew")
@patch("homebrew_releaser.app.setup_homebrew_tap")
@patch("homebrew_releaser.app.make_formula_folder")
@patch("homebrew_releaser.app.setup_git")
@patch("homebrew_releaser.app.copy_formula_file_to_git")
@patch("homebrew_releaser.app.add_git")
@patch("homebrew_releaser.app.commit_git")
@patch("homebrew_releaser.app.push_git")
@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.generate_formula_data")
@patch("homebrew_releaser.app.calculate_checksum", return_value=("123", "mock-repo"))
@patch("homebrew_releaser.app._download_archive")
@patch("homebrew_releaser.app.make_github_get_request")
@patch("homebrew_releaser.app._check_required_env_variables")
def test_run_github_action_target_matrix(
    mock_check_env_variables,
    mock_make_github_get_request,
    mock_download_archive,
    mock_calculate_checksum,
    mock_generate_formula,
    mock_write_file,
    mock_push_formula,
    mock_commit_formula,
    mock_add_formula,
    mock_copy_formula_file_to_git,
    mock_setup_git,
    mock_make_formula_folder,
    mock_setup_homebrew_tap,
    mock_get_homebrew_repository,
    mock_get_homebrew_version,
    mock_logger,
    mock_upload_checksum_file,
):
    """Tests that we append checksum URLs to the list when the user passes matrix targets."""
    run_github_action()

    # TODO: Assert these `called_with` eventually
    mock_logger.assert_called()
    mock_get_homebrew_version.assert_called()
    mock_check_env_variables.assert_called_once()
    assert mock_make_github_get_request.call_count == 2
    assert mock_download_archive.call_count == 6
    assert mock_calculate_checksum.call_count == 6
    mock_generate_formula.assert_called_once()
    assert mock_write_file.call_count == 2
    mock_setup_homebrew_tap.assert_called_once()
    mock_make_formula_folder.assert_called_once()
    mock_setup_git.assert_called_once()
    mock_copy_formula_file_to_git.assert_called_once()
    mock_add_formula.assert_called_once()
    mock_commit_formula.assert_called_once()
    mock_push_formula.assert_called_once()


@patch("woodchips.Logger")
def test_setup_logger(mock_logger):
    _setup_logger()

    mock_logger.assert_called_once()


@patch("homebrew_releaser.app.GITHUB_TOKEN", "123")
@patch("homebrew_releaser.app.HOMEBREW_OWNER", "Justintime50")
@patch("homebrew_releaser.app.HOMEBREW_TAP", "homebrew-formulas")
@patch("homebrew_releaser.app.INSTALL", 'bin.install "src/my-script.sh" => "my-script"')
@patch("sys.exit")
def test_check_required_env_variables(mock_system_exit):
    _check_required_env_variables()

    mock_system_exit.assert_not_called()


@patch("sys.exit")
def test_check_required_env_variables_missing_env_variable(mock_system_exit):
    with pytest.raises(SystemExit) as error:
        _check_required_env_variables()
        mock_system_exit.assert_called_once()

    assert (
        str(error.value)
        == "You must provide all necessary environment variables. Please reference the Homebrew Releaser documentation."
    )


@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.make_github_get_request")
def test_download_public_archive(mock_make_github_get_request, mock_write_file):
    url = f"{GITHUB_BASE_URL}/repos/Justintime50/homebrew-releaser/archive/refs/tags/v0.1.0.tar.gz"
    _download_archive(url, True)

    mock_make_github_get_request.assert_called_once_with(url=url, stream=True)
    mock_write_file.assert_called_once()  # TODO: Assert `called_with` here instead


@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.make_github_get_request")
def test_download_private_archive(mock_make_github_get_request, mock_write_file):
    url = f"{GITHUB_BASE_API_URL}/repos/Justintime50/homebrew-releaser/tarball/v0.1.0"
    _download_archive(url, False)

    mock_make_github_get_request.assert_called_once_with(url=url, stream=False)
    mock_write_file.assert_called_once()  # TODO: Assert `called_with` here instead
    mock_write_file.assert_called_once()  # TODO: Assert `called_with` here instead


@patch("homebrew_releaser.app.HOMEBREW_TAP", "123")
@patch("homebrew_releaser.app.UPDATE_PYTHON_RESOURCES", True)
@patch("sys.exit")
@patch("homebrew_releaser.app.upload_checksum_file")
@patch("woodchips.get")
@patch("homebrew_releaser.app.get_homebrew_version")
@patch("homebrew_releaser.app.get_homebrew_repository", return_value="/opt/homebrew")
@patch("homebrew_releaser.app.setup_homebrew_tap")
@patch("homebrew_releaser.app.make_formula_folder")
@patch("homebrew_releaser.app.setup_git")
@patch("homebrew_releaser.app.copy_formula_file_to_git")
@patch("homebrew_releaser.app.add_git")
@patch("homebrew_releaser.app.push_git")
@patch("homebrew_releaser.app.write_file")
@patch("homebrew_releaser.app.generate_formula_data")
@patch("homebrew_releaser.app.calculate_checksum", return_value=("123", "mock-repo"))
@patch("homebrew_releaser.app._download_archive")
@patch("homebrew_releaser.app.make_github_get_request")
@patch("homebrew_releaser.app._check_required_env_variables")
@patch("homebrew_releaser.app.update_python_resources")
def test_non_critical_warnings_raised(
    mock_update_python_resources,
    mock_check_env_variables,
    mock_make_github_get_request,
    mock_download_archive,
    mock_calculate_checksum,
    mock_generate_formula,
    mock_write_file,
    mock_push_formula,
    mock_add_formula,
    mock_copy_formula_file_to_git,
    mock_setup_git,
    mock_make_formula_folder,
    mock_setup_homebrew_tap,
    mock_get_homebrew_repository,
    mock_get_homebrew_version,
    mock_logger,
    mock_upload_checksum_file,
    mock_system_exit,
):
    with patch("homebrew_releaser.git._run_git_subprocess") as mock_run_git_subprocess:
        mock_run_git_subprocess.side_effect = subprocess.CalledProcessError(
            returncode=1, cmd=["git", "commit"], output="nothing to commit"
        )

        with pytest.raises(SystemExit) as error:
            run_github_action()
            mock_system_exit.assert_called_once()

        assert str(error.value) == (
            "Your release most likely succeeded (check logs above); "
            "however, we are failing the build to surface these non-critical warnings to you."
        )
