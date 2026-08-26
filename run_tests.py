import sys

import pytest


if __name__ == "__main__":
    # The local Python readline extension crashes during pytest startup.
    # Pytest treats the unavailable optional module correctly.
    sys.modules["readline"] = None
    raise SystemExit(pytest.main())
