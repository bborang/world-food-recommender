# FastAPI 백엔드
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

import recommender
import mealdb_client as mdb

app = FastAPI(
    title="세계 요리 추천 API",
    description="TheMealDB 기반 세계 요리 추천 서비스 백엔드",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class RecommendRequest(BaseModel):
    category: Optional[str] = None   # 먹고 싶은 종류
    continent: Optional[str] = None  # 선호 대륙 (유럽/아시아/아메리카/아프리카/중동)
    mood: Optional[str] = None       # 오늘의 상황


@app.get("/health")
def health():
    """헬스 체크. docker-compose healthcheck에서 사용합니다."""
    return {"status": "ok"}


@app.post("/recommend")
def recommend_meals(req: RecommendRequest):
    """
    메인 추천 엔드포인트.
    카테고리·대륙·상황을 받아 세계 요리 목록을 JSON으로 반환합니다.
    반환: {"results": [{name, thumb, category, area, ingredients, instructions, youtube, reason}]}
    """
    results = recommender.recommend(
        category=req.category,
        continent=req.continent,
        mood=req.mood,
    )
    return {"results": results}


@app.get("/random")
def random_meal():
    """랜덤 요리 1개를 반환합니다."""
    meal = mdb.get_random_meal()
    if not meal:
        return {"meal": None}
    return {
        "meal": {
            "id": meal.get("idMeal"),
            "name": meal.get("strMeal"),
            "thumb": meal.get("strMealThumb"),
            "category": meal.get("strCategory"),
            "area": meal.get("strArea"),
            "ingredients": mdb.extract_ingredients(meal),
            "instructions": meal.get("strInstructions", ""),
            "youtube": meal.get("strYoutube"),
            "description": recommender.describe_meal(meal),
        }
    }
