import pylab as p
from fastapi import APIRouter

from src.config.paths import LIBRARY_DIR

router = APIRouter(
    prefix="/library",
    tags=["library"],
)

@router.get("")
def list_models():
    return [
        {
            "name": p.stem.replace("-", " ").title(),
            "file": p.name,
            "url": f"/library/files/{p.name}",
        }
        for p in sorted(LIBRARY_DIR.glob("*.glb"))
    ]