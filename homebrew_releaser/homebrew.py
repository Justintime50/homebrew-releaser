import shutil
import subprocess  # nosec B404

import woodchips

from homebrew_releaser.constants import (
    HOMEBREW_OWNER,
    HOMEBREW_TAP,
    LOGGER_NAME,
    TIMEOUT,
)


def update_python_resources(formula_dir: str, formula_filename: str) -> None:
    """Runs brew update-python-resources on the formula to add Python resources."""
    logger = woodchips.get(LOGGER_NAME)

    brew_path = shutil.which("brew")
    formula_name = f"{HOMEBREW_OWNER}/{HOMEBREW_TAP}/{formula_filename.removesuffix('.rb')}"

    try:
        subprocess.check_output(
            (
                f"brew developer on && cd {formula_dir} && {brew_path} update-python-resources "
                f"--install-dependencies {formula_name}"
            ),
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
            shell=True,  # nosec
        )
        logger.info("Updated Python resources successfully.")
    except subprocess.CalledProcessError as e:
        error_output = e.output if hasattr(e, "output") else ""

        raise SystemExit(f"An error occurred while updating Python resources: {error_output}")


def setup_homebrew_tap(homebrew_owner: str, homebrew_tap: str) -> None:
    """Sets up the Homebrew tap."""
    logger = woodchips.get(LOGGER_NAME)

    brew_path = shutil.which("brew")

    try:
        subprocess.check_output(
            f"{brew_path} tap {homebrew_owner}/{homebrew_tap}",
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
            shell=True,  # nosec
        )
        logger.info("Set up Homebrew tap successfully.")
    except subprocess.CalledProcessError as e:
        error_output = e.output if hasattr(e, "output") else ""

        raise SystemExit(f"An error occurred while setting up Homebrew tap: {error_output}")


def get_homebrew_version() -> str:
    """Gets the Homebrew version in use."""
    brew_path = shutil.which("brew")

    try:
        version = subprocess.check_output(
            f"{brew_path} --version",
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
            shell=True,  # nosec
        )
    except subprocess.CalledProcessError as e:
        error_output = e.output if hasattr(e, "output") else ""

        raise SystemExit(f"An error occurred while getting Homebrew version: {error_output}")

    return version.splitlines()[0]


def get_homebrew_repository() -> str:
    """Gets the Homebrew repository path."""
    brew_path = shutil.which("brew")

    try:
        repository = subprocess.check_output(
            f"{brew_path} --repository",
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
            shell=True,  # nosec
        )
    except subprocess.CalledProcessError as e:
        error_output = e.output if hasattr(e, "output") else ""

        raise SystemExit(f"An error occurred while getting Homebrew repository: {error_output}")

    return repository.strip()
