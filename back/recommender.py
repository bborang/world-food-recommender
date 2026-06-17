# 추천 로직
# 카테고리·대륙·상황을 조합해 세계 요리를 추천합니다.

from typing import Optional
import config
import mealdb_client as mdb


def _build_description(meal: dict) -> str:
    """메뉴별 고유 한줄 소개를 생성합니다."""
    area_ko = config.AREA_KO.get(meal.get("strArea", ""), "")
    cat_ko = config.CATEGORY_KO.get(meal.get("strCategory", ""), "")

    top_ings = []
    for i in range(1, 6):
        ing = (meal.get(f"strIngredient{i}") or "").strip()
        if ing:
            top_ings.append(ing)

    parts = []
    if top_ings[:3]:
        parts.append(f"{', '.join(top_ings[:3])}을 주재료로 한")
    if area_ko:
        parts.append(f"{area_ko} 스타일")
    if cat_ko:
        parts.append(cat_ko)
    parts.append("요리예요.")
    return " ".join(parts)


def describe_meal(meal: dict) -> str:
    """외부(main.py)에서 메뉴 한줄 소개를 생성할 때 사용합니다."""
    return _build_description(meal)


def recommend(
    category: Optional[str],
    continent: Optional[str],
    mood: Optional[str],
) -> list[dict]:
    """
    추천 파이프라인:
    1. 카테고리 filter.php → category_ids
    2. 대륙 소속 지역들 filter.php → continent_ids
    3. 대륙 선택 시 해당 대륙 요리만 후보 풀로 사용 (다른 대륙 배제)
    4. 카테고리 일치 여부로 가산점 부여
    5. 상위 N개 lookup.php 상세 조회 후 반환
    """
    # 1. 카테고리 후보
    category_ids: set[str] = set()
    if category:
        for m in mdb.filter_by_category(category):
            category_ids.add(m["idMeal"])

    # 2. 대륙 후보 (JSON에 정의된 나라만 포함)
    continent_ids: set[str] = set()
    if continent:
        for area in config.CONTINENT_AREAS.get(continent, []):
            for m in mdb.filter_by_area(area):
                continent_ids.add(m["idMeal"])

    # 3. 후보 풀 결정
    if continent_ids:
        all_ids = continent_ids  # 대륙 선택 시 해당 대륙 요리만
    else:
        all_ids = category_ids
        if not all_ids:
            for m in mdb.filter_by_category("Chicken"):
                all_ids.add(m["idMeal"])
            category_ids = all_ids.copy()

    # 4. 점수 계산 (카테고리 일치 시 가산점)
    scores: dict[str, float] = {mid: 1.0 for mid in all_ids}
    for mid in all_ids:
        if mid in category_ids:
            scores[mid] += config.CATEGORY_WEIGHT

    # 5. 상위 N개 상세 조회
    top_ids = sorted(scores, key=lambda x: scores[x], reverse=True)[:config.MAX_LOOKUP_COUNT]
    detailed = [mdb.lookup_meal(mid) for mid in top_ids]
    detailed = [m for m in detailed if m]

    results = []
    for meal in detailed[:config.MAX_RESULTS]:
        instructions = meal.get("strInstructions", "")
        results.append({
            "id": meal.get("idMeal"),
            "name": meal.get("strMeal"),
            "thumb": meal.get("strMealThumb"),
            "category": meal.get("strCategory"),
            "area": meal.get("strArea"),
            "ingredients": mdb.extract_ingredients(meal),
            "instructions": instructions,
            "instructions_summary": instructions[:300] + ("..." if len(instructions) > 300 else ""),
            "youtube": meal.get("strYoutube"),
            "reason": _build_description(meal),
        })

    return results
