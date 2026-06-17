# TheMealDB API 클라이언트
# TheMealDB 호출을 담당하는 모듈. FastAPI 백엔드에서만 사용합니다.

import requests
from typing import Optional

BASE_URL = "https://www.themealdb.com/api/json/v1/1"

# 인메모리 캐시: 동일 요청의 중복 API 호출을 방지합니다.
_cache: dict = {}


def _get(endpoint: str, params: dict | None = None) -> dict:
    """TheMealDB에 GET 요청을 보내고 JSON을 반환합니다. 결과를 캐싱합니다."""
    url = BASE_URL + endpoint
    cache_key = url + (str(sorted(params.items())) if params else "")
    if cache_key in _cache:
        return _cache[cache_key]
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        _cache[cache_key] = data
        return data
    except Exception:
        return {}


def filter_by_category(category: str) -> list[dict]:
    """카테고리로 요리 목록을 필터링합니다. 반환: [{idMeal, strMeal, strMealThumb}, ...]"""
    data = _get("/filter.php", {"c": category})
    return data.get("meals") or []


def filter_by_area(area: str) -> list[dict]:
    """지역(나라)으로 요리 목록을 필터링합니다."""
    data = _get("/filter.php", {"a": area})
    return data.get("meals") or []


def lookup_meal(meal_id: str) -> Optional[dict]:
    """idMeal로 요리 상세 정보를 조회합니다. 재료·조리법·유튜브 링크 포함."""
    data = _get("/lookup.php", {"i": meal_id})
    meals = data.get("meals")
    return meals[0] if meals else None


def get_random_meal() -> Optional[dict]:
    """랜덤 요리 1개의 상세 정보를 반환합니다. (캐싱 없음)"""
    try:
        resp = requests.get(BASE_URL + "/random.php", timeout=10)
        resp.raise_for_status()
        meals = resp.json().get("meals")
        return meals[0] if meals else None
    except Exception:
        return None


def extract_ingredients(meal: dict) -> list[str]:
    """lookup 결과에서 재료+계량 목록을 추출합니다. (strIngredient1~20 파싱)"""
    ingredients = []
    for i in range(1, 21):
        ing = (meal.get(f"strIngredient{i}") or "").strip()
        measure = (meal.get(f"strMeasure{i}") or "").strip()
        if ing:
            ingredients.append(f"{measure} {ing}".strip())
    return ingredients
