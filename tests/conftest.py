import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def temp_file():
    """Create a temporary file for testing."""
    with tempfile.NamedTemporaryFile(mode='w+', delete=False) as f:
        yield Path(f.name)
    Path(f.name).unlink(missing_ok=True)


@pytest.fixture
def mock_requests():
    """Mock requests module for HTTP testing."""
    return MagicMock()


@pytest.fixture
def sample_html():
    """Sample HTML content for BeautifulSoup testing."""
    return """
    <html>
        <head><title>Test Page</title></head>
        <body>
            <div class="content">
                <p>Sample paragraph</p>
                <a href="https://example.com">Link</a>
            </div>
        </body>
    </html>
    """


@pytest.fixture
def mock_config():
    """Mock configuration object."""
    config = MagicMock()
    config.get.return_value = "default_value"
    config.api_key = "test_api_key"
    config.base_url = "https://api.example.com"
    return config


@pytest.fixture
def caplog_debug(caplog):
    """Capture log messages at DEBUG level and above."""
    import logging
    caplog.set_level(logging.DEBUG)
    return caplog


@pytest.fixture(autouse=True)
def reset_environment():
    """Reset environment variables before each test."""
    import os
    original_environ = os.environ.copy()
    yield
    os.environ.clear()
    os.environ.update(original_environ)


@pytest.fixture
def mock_file_system():
    """Mock file system operations."""
    mock_fs = MagicMock()
    mock_fs.exists.return_value = True
    mock_fs.read_text.return_value = "mock file content"
    mock_fs.write_text.return_value = None
    return mock_fs