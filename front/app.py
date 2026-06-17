import os
import requests
import streamlit as st

BACKEND_URL = os.environ.get("BACKEND_URL", "http://localhost:8000")

CATEGORY_KO = {
    "Beef": "소고기 요리", "Breakfast": "아침 식사",
    "Chicken": "닭고기 요리", "Dessert": "디저트",
    "Goat": "염소 요리", "Lamb": "양고기 요리",
    "Miscellaneous": "기타", "Pasta": "파스타",
    "Pork": "돼지고기 요리", "Seafood": "해산물",
    "Side": "사이드 디쉬", "Starter": "전채 요리",
    "Vegan": "비건", "Vegetarian": "채식",
}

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

# 입력 선택지
CATEGORIES = [
    ("선택 안 함", None),
    ("닭고기 요리", "Chicken"),
    ("소고기 요리", "Beef"),
    ("해산물", "Seafood"),
    ("파스타", "Pasta"),
    ("디저트", "Dessert"),
]

CONTINENTS = [
    ("상관없음", None),
    ("유럽", "유럽"),
    ("아시아", "아시아"),
    ("아메리카", "아메리카"),
    ("아프리카", "아프리카"),
    ("중동", "중동"),
]

MOODS = [
    ("선택 안 함", None),
    ("혼밥 (간단하게 혼자)", "solo"),
    ("손님 대접 (특별한 날)", "guest"),
    ("야식 (늦은 밤 출출할 때)", "night"),
]


# ── 요리 카드 렌더링 ─────────────────────────────────────────────────
def render_meal_card(meal: dict, rank: int):
    """요리 한 개를 카드 형태로 화면에 표시합니다."""
    cat_ko = CATEGORY_KO.get(meal.get("category", ""), meal.get("category", ""))
    area_ko = AREA_KO.get(meal.get("area", ""), meal.get("area", ""))

    st.markdown(f"---\n### {rank}위. {meal.get('name', '')}")

    col_img, col_info = st.columns([1, 2])

    with col_img:
        if meal.get("thumb"):
            st.image(meal["thumb"], use_column_width=True)
        st.markdown(f"**종류** {cat_ko}")
        st.markdown(f"**나라** {area_ko}")

    with col_info:
        st.info(f"💡 {meal.get('reason', '')}")

        st.markdown("**재료**")
        ings = meal.get("ingredients", [])
        half = (len(ings) + 1) // 2
        c1, c2 = st.columns(2)
        with c1:
            for ing in ings[:half]:
                st.markdown(f"- {ing}")
        with c2:
            for ing in ings[half:]:
                st.markdown(f"- {ing}")

        st.markdown("**조리법 요약**")
        summary = meal.get("instructions_summary", "")
        if summary:
            st.text(summary)

        if meal.get("youtube"):
            st.markdown(f"[▶ 유튜브에서 전체 조리법 보기]({meal['youtube']})")


# 페이지 설정 
st.set_page_config(
    page_title="오늘 만들어 먹을 세계 요리 추천",
    layout="wide",
)

st.title("🍽️ 오늘 만들어먹을 세계 요리 추천")
st.caption("원하는 종류·대륙·상황을 고르면 딱 맞는 세계 요리를 추천해 드려요!")

# 사이드바: 입력 폼
with st.sidebar:
    st.header("나의 취향 입력")

    cat_labels = [c[0] for c in CATEGORIES]
    cat_values = [c[1] for c in CATEGORIES]
    selected_cat_label = st.selectbox("먹고 싶은 종류", cat_labels)
    selected_category = cat_values[cat_labels.index(selected_cat_label)]

    cont_labels = [c[0] for c in CONTINENTS]
    cont_values = [c[1] for c in CONTINENTS]
    selected_cont_label = st.selectbox("선호하는 대륙", cont_labels)
    selected_continent = cont_values[cont_labels.index(selected_cont_label)]

    mood_labels = [m[0] for m in MOODS]
    mood_values = [m[1] for m in MOODS]
    selected_mood_label = st.selectbox("오늘의 상황", mood_labels)
    selected_mood = mood_values[mood_labels.index(selected_mood_label)]

    st.markdown("---")

    recommend_btn = st.button("🔍 요리 추천받기", type="primary", use_container_width=True)
    random_btn = st.button("🎲 오늘의 랜덤 요리", use_container_width=True)


# 메인 화면 
if recommend_btn:
    if not selected_category and not selected_continent:
        st.warning("⚠️ 종류 또는 대륙을 하나 이상 선택해 주세요!")
    else:
        with st.spinner("🍳 맞춤 요리를 찾는 중..."):
            try:
                payload = {
                    "category": selected_category,
                    "continent": selected_continent,
                    "mood": selected_mood,
                }
                resp = requests.post(
                    f"{BACKEND_URL}/recommend",
                    json=payload,
                    timeout=30,
                )
                resp.raise_for_status()
                results = resp.json().get("results", [])

                if results:
                    for i, meal in enumerate(results, 1):
                        render_meal_card(meal, i)
                else:
                    st.info("😅 조건에 맞는 요리를 찾지 못했어요. 다른 조건을 선택해 보세요!")
            except requests.exceptions.ConnectionError:
                st.error(" 백엔드 서버에 연결할 수 없습니다.")
            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")

elif random_btn:
    with st.spinner("🎲 오늘의 랜덤 요리를 고르는 중..."):
        try:
            resp = requests.get(f"{BACKEND_URL}/random", timeout=15)
            resp.raise_for_status()
            meal = resp.json().get("meal")
            if meal:
                cat_ko = CATEGORY_KO.get(meal.get("category", ""), meal.get("category", ""))
                area_ko = AREA_KO.get(meal.get("area", ""), meal.get("area", ""))
                col1, col2 = st.columns([1, 2])
                with col1:
                    if meal.get("thumb"):
                        st.image(meal["thumb"], use_column_width=True)
                with col2:
                    st.subheader(meal.get("name", ""))
                    if meal.get("description"):
                        st.info(f"💡 {meal['description']}")
                    st.markdown(f"**종류** {cat_ko} | **나라** {area_ko}")
                    ings = meal.get("ingredients", [])
                    st.markdown(
                        "**재료** " + ", ".join(ings[:8])
                        + ("..." if len(ings) > 8 else "")
                    )
                    instructions = meal.get("instructions", "")
                    st.text(instructions[:300] + ("..." if len(instructions) > 300 else ""))
                    if meal.get("youtube"):
                        st.markdown(f"[▶ 유튜브에서 조리법 보기]({meal['youtube']})")
            else:
                st.warning("랜덤 요리를 불러오지 못했어요. 다시 시도해 보세요.")
        except Exception as e:
            st.error(f"❌ 오류: {e}")

else:
    st.markdown("""
    ### 사용 방법

    1. **왼쪽 사이드바**에서 먹고 싶은 **종류**를 선택하세요
    2. 원하는 **대륙** (유럽·아시아·아메리카 등)을 골라보세요
    3. **오늘의 상황**을 고르면 상황에 맞는 추천 이유가 함께 제공돼요
    4. **🔍 요리 추천받기** 버튼을 누르면 추천 요리가 나타납니다!

    """)
