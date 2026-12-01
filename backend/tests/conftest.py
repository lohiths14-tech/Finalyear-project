"""
Pytest fixtures — async engine, test client, sample image.

ML packages (torch, cv2, onnxruntime, etc.) are stubbed out when not
installed so the full test suite runs in CI without GPU dependencies.
"""
from collections.abc import AsyncGenerator
import os
import sys
from types import ModuleType
from unittest.mock import MagicMock

# ── Stub heavy ML packages before any app import ─────────────────────────────

def _make_stub(name: str) -> ModuleType:
    stub = MagicMock(spec=ModuleType(name))
    stub.__name__ = name
    stub.__spec__ = None
    return stub


_ML_PACKAGES = [
    "torch", "torch.nn", "torch.nn.functional", "torch.optim",
    "torch.utils", "torch.utils.data", "torch.cuda", "torch.jit",
    "torch.onnx", "torchvision", "torchvision.transforms",
    "torchvision.models", "torchaudio",
    "cv2",
    "onnx", "onnxruntime",
    "timm",
    "ultralytics",
    "einops",
    "albumentations",
    "optuna",
    "mlflow",
    "torch_geometric", "torch_geometric.nn", "torch_geometric.data",
    "matplotlib", "matplotlib.pyplot", "matplotlib.figure",
    "sklearn", "sklearn.calibration", "sklearn.metrics",
    "scipy.stats", "scipy.spatial", "scipy.spatial.distance",
]

for _pkg in _ML_PACKAGES:
    if _pkg not in sys.modules:
        try:
            __import__(_pkg)
        except ImportError:
            sys.modules[_pkg] = _make_stub(_pkg)

# Specific torch stubs that need real-ish attributes
if isinstance(sys.modules.get("torch"), MagicMock):
    _torch = sys.modules["torch"]
    _torch.cuda.is_available.return_value = False  # type: ignore
    _torch.device.return_value = "cpu"  # type: ignore
    _torch.float32 = "float32"  # type: ignore
    _torch.no_grad = MagicMock(return_value=MagicMock(__enter__=MagicMock(return_value=None), __exit__=MagicMock(return_value=False)))  # type: ignore

# ── Standard fixtures ─────────────────────────────────────────────────────────

from httpx import ASGITransport, AsyncClient
import numpy as np
import pytest
import pytest_asyncio
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.environ["DB_DIR"] = ":memory:"
os.environ.setdefault("AUTH_DISABLED", "true")
os.environ.setdefault("DATABASE_URL", "sqlite+aiosqlite:///:memory:")

from app.db.database import Base, get_db
from app.main import app

TEST_DB = "sqlite+aiosqlite:///:memory:"
_test_engine = create_async_engine(TEST_DB, echo=False)
_test_session = async_sessionmaker(_test_engine, expire_on_commit=False, class_=AsyncSession)


@pytest_asyncio.fixture
async def setup_db():
    async with _test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with _test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def client(setup_db) -> AsyncGenerator[AsyncClient, None]:
    async def _override_get_db():
        async with _test_session() as session:
            yield session

    app.dependency_overrides[get_db] = _override_get_db

    from app.services.inference_service import InferenceService
    app.state.inference_service = InferenceService()

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()


@pytest.fixture
def green_image_bytes() -> bytes:
    """128×128 synthetic green field image as JPEG bytes."""
    img = np.zeros((128, 128, 3), dtype=np.uint8)
    img[:, :, 1] = 150  # green channel
    # Encode as JPEG using only numpy (no cv2 needed in CI)
    import struct
    import zlib

    def _png_bytes(arr: np.ndarray) -> bytes:
        h, w = arr.shape[:2]
        raw = b"".join(b"\x00" + arr[y].tobytes() for y in range(h))
        compressed = zlib.compress(raw)

        def chunk(tag: bytes, data: bytes) -> bytes:
            c = struct.pack(">I", len(data)) + tag + data
            return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

        return (
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", compressed)
            + chunk(b"IEND", b"")
        )

    return _png_bytes(img)
