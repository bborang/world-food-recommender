# 오늘 만들어 먹을 세계 요리 추천

먹고 싶은 종류, 선호하는 대륙, 오늘의 상황을 선택하면 TheMealDB 기반으로 세계 요리를 추천하고 레시피·재료·유튜브 영상까지 보여주는 웹 애플리케이션입니다.

## 기술 스택

| 역할 | 기술 |
|------|------|
| 프론트엔드 | Python · Streamlit |
| 백엔드 | Python · FastAPI |
| 컨테이너 | Docker · docker-compose |
| 외부 API | [TheMealDB](https://www.themealdb.com/api.php) (무료, 인증 불필요) |
| 배포 | AWS EC2 |

## 프로젝트 구조

```
world-food-recommender/
├── front/
│   ├── app.py              # Streamlit UI (입력 → FastAPI 요청 → 결과 카드 표시)
│   ├── requirements.txt
│   └── Dockerfile
├── back/
│   ├── main.py             # FastAPI 엔드포인트 (/recommend, /random, /health)
│   ├── recommender.py      # 추천 로직 (카테고리·대륙 점수 계산)
│   ├── mealdb_client.py    # TheMealDB API 호출 래퍼 + 캐싱
│   ├── config.py           # 가중치·매핑 상수 (수정 포인트)
│   ├── data/
│   │   └── continent_areas.json  # 대륙별 나라 목록
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

