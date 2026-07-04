from pathlib import Path

from src.cli.main import build_parser
from src.core.config import load_config
from src.models.document import Document
from src.parser.base import BaseParser
from src.provider.base import BaseProvider


def test_project_modules_import() -> None:
    assert Path("src").exists()
    assert Path("config/settings.yaml").exists()
    parser = build_parser()
    assert parser.prog == "semantic-file-manager"
    config = load_config("config/settings.yaml")
    assert config["app"]["name"] == "semantic-file-manager"

    doc = Document(path=Path("example.pdf"), source_type="pdf")
    assert doc.path.name == "example.pdf"

    assert issubclass(BaseParser, object)
    assert issubclass(BaseProvider, object)
