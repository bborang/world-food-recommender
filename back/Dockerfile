# ── 백엔드 Dockerfile ──────────────────────────────────────────────────
# Python 3.11 slim 이미지를 베이스로 사용
FROM python:3.11-slim

# 작업 디렉터리 설정
WORKDIR /app

# 의존성을 먼저 복사·설치 (레이어 캐시 활용 — 코드 변경 시 재설치 생략)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 소스 코드 전체 복사
COPY . .

# FastAPI 서버가 사용할 포트
EXPOSE 8000

# uvicorn으로 FastAPI 앱 실행
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
