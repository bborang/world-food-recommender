# 추천 가중치 및 설정
# 이 파일의 값을 수정해 추천 동작을 조정할 수 있습니다.

# 점수 가중치
CATEGORY_WEIGHT = 3   # 카테고리(종류)가 일치할 때 추가 점수
CONTINENT_WEIGHT = 3  # 선택한 대륙 소속 나라 요리일 때 추가 점수

# 후보 선정 제한
MAX_LOOKUP_COUNT = 8  # 점수 상위 몇 개까지 lookup.php 상세 조회할지
MAX_RESULTS = 3       # 최종 추천 결과 개수

# 대륙 → TheMealDB 지역(area) 매핑
# 나라 목록을 바꾸려면 back/data/continent_areas.json 을 수정하세요.
import json as _json, os as _os
with open(_os.path.join(_os.path.dirname(__file__), "data", "continent_areas.json"), encoding="utf-8") as _f:
    CONTINENT_AREAS: dict[str, list[str]] = _json.load(_f)

# 카테고리 한국어 매핑 (결과 카드 표시용)
CATEGORY_KO = {
    "Beef": "소고기 요리",
    "Breakfast": "아침 식사",
    "Chicken": "닭고기 요리",
    "Dessert": "디저트",
    "Goat": "염소 요리",
    "Lamb": "양고기 요리",
    "Miscellaneous": "기타",
    "Pasta": "파스타",
    "Pork": "돼지고기 요리",
    "Seafood": "해산물",
    "Side": "사이드 디쉬",
    "Starter": "전채 요리",
    "Vegan": "비건",
    "Vegetarian": "채식",
}

# 지역(나라) 한국어 매핑 (결과 카드 표시용)
AREA_KO = {
    "American": "미국", "British": "영국", "Canadian": "캐나다",
    "Chinese": "중국", "Croatian": "크로아티아", "Dutch": "네덜란드",
    "Egyptian": "이집트", "Filipino": "필리핀", "French": "프랑스",
    "Greek": "그리스", "Indian": "인도", "Irish": "아일랜드",
    "Italian": "이탈리아", "Jamaican": "자메이카", "Japanese": "일본",
    "Kenyan": "케냐", "Malaysian": "말레이시아", "Mexican": "멕시코",
    "Moroccan": "모로코", "Polish": "폴란드", "Portuguese": "포르투갈",
    "Russian": "러시아", "Spanish": "스페인", "Thai": "태국",
    "Tunisian": "튀니지", "Turkish": "터키", "Ukrainian": "우크라이나",
    "Vietnamese": "베트남",
}
