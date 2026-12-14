#!/usr/bin/env python3
"""도로명주소 검색기 — 검색어로 도로명·지번 주소와 우편번호를 찾아 목록으로 출력합니다. 폼 입력 보조·콜센터 주소 확인용."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
