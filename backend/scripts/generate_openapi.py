from __future__ import annotations

import json
from pathlib import Path

from fastapi.openapi.utils import get_openapi

from app.main import app


def main() -> None:
    schema = get_openapi(title=app.title, version="1.0.0", description="BuyFlow API", routes=app.routes)
    output = Path(__file__).resolve().parents[1] / "openapi.json"
    output.write_text(json.dumps(schema, indent=2))
    print(f"OpenAPI schema written to {output}")


if __name__ == "__main__":
    main()
