import shutil
import subprocess  # nosec B404

import woodchips

from homebrew_releaser.constants import (
    HOMEBREW_OWNER,
    HOMEBREW_TAP,
    LOGGER_NAME,
    TIMEOUT,
)


def _get_brew_path() -> str:
    """Resolves the path to the Homebrew binary."""
    return shutil.which("brew") or "brew"


def update_python_resources(formula_dir: str, formula_filename: str) -> None:
    """Runs brew update-python-resources on the formula to add Python resources."""
    logger = woodchips.get(LOGGER_NAME)

    brew_path = _get_brew_path()
    formula_name = f"{HOMEBREW_OWNER}/{HOMEBREW_TAP}/{formula_filename.removesuffix('.rb')}"

    try:
        subprocess.check_output(  # nosec B603
            [brew_path, "developer", "on"],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
        )
        subprocess.check_output(  # nosec B603
            [brew_path, "update-python-resources", "--install-dependencies", formula_name],
            cwd=formula_dir,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
        )
        logger.info("Updated Python resources successfully.")
    except subprocess.CalledProcessError as e:
        error_output = e.output if hasattr(e, "output") else ""

        raise SystemExit(f"An error occurred while updating Python resources: {error_output}")


def setup_homebrew_tap(homebrew_owner: str, homebrew_tap: str) -> None:
    """Sets up the Homebrew tap."""
    logger = woodchips.get(LOGGER_NAME)

    brew_path = _get_brew_path()

    try:
        subprocess.check_output(  # nosec B603
            [brew_path, "tap", f"{homebrew_owner}/{homebrew_tap}"],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
        )
        logger.info("Set up Homebrew tap successfully.")
    except subprocess.CalledProcessError as e:
        error_output = e.output if hasattr(e, "output") else ""

        raise SystemExit(f"An error occurred while setting up Homebrew tap: {error_output}")


def get_homebrew_version() -> str:
    """Gets the Homebrew version in use."""
    brew_path = _get_brew_path()

    try:
        version = subprocess.check_output(  # nosec B603
            [brew_path, "--version"],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
        )
    except subprocess.CalledProcessError as e:
        error_output = e.output if hasattr(e, "output") else ""

        raise SystemExit(f"An error occurred while getting Homebrew version: {error_output}")

    return version.splitlines()[0]


def get_homebrew_repository() -> str:
    """Gets the Homebrew repository path."""
    brew_path = _get_brew_path()

    try:
        repository = subprocess.check_output(  # nosec B603
            [brew_path, "--repository"],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=TIMEOUT,
        )
    except subprocess.CalledProcessError as e:
        error_output = e.output if hasattr(e, "output") else ""

        raise SystemExit(f"An error occurred while getting Homebrew repository: {error_output}")

    return repository.strip()
