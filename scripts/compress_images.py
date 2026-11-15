"""웹용 JPEG 생성. 기본은 미리보기, --apply로 저장하며 원본은 별도 보관한다."""

import argparse
from io import BytesIO
from pathlib import Path
import shutil

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]


def compress(path: Path, max_side: int, max_bytes: int) -> bytes:
    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")
    image.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
    while True:
        for quality in (90, 85, 80, 75, 70):
            output = BytesIO()
            image.save(output, "JPEG", quality=quality, optimize=True, progressive=True)
            if output.tell() <= max_bytes:
                return output.getvalue()
        if max(image.size) <= 320:
            raise ValueError(f"목표 용량에 맞출 수 없습니다: {path.name}")
        image.thumbnail(tuple(max(1, int(n * .85)) for n in image.size), Image.Resampling.LANCZOS)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="압축 결과 저장")
    parser.add_argument("--max-side", type=int, default=2000)
    parser.add_argument("--max-bytes", type=int, default=950_000)
    args = parser.parse_args()
    if args.max_side < 320 or args.max_bytes < 10_000:
        parser.error("max-side는 320 이상, max-bytes는 10000 이상이어야 합니다.")
    for path in sorted((ROOT / "assets" / "images").glob("*.jpg")):
        with Image.open(path) as image:
            needs_compression = max(image.size) > args.max_side or path.stat().st_size > args.max_bytes
        if not needs_compression:
            print(f"{path.name}: 이미 기준 충족")
            continue
        data = compress(path, args.max_side, args.max_bytes)
        print(f"{path.name}: {path.stat().st_size:,} -> {len(data):,} bytes")
        if args.apply:
            backup = ROOT / ".image-originals" / path.name
            backup.parent.mkdir(exist_ok=True)
            if not backup.exists():
                shutil.copy2(path, backup)
            temporary = path.with_suffix(".jpg.tmp")
            temporary.write_bytes(data)
            temporary.replace(path)


if __name__ == "__main__":
    main()
