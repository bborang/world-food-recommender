# ── 프론트엔드 Dockerfile ─────────────────────────────────────────────
# Python 3.11 slim 이미지를 베이스로 사용
FROM python:3.11-slim

# 작업 디렉터리 설정
WORKDIR /app

# 의존성을 먼저 복사·설치 (레이어 캐시 활용)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 소스 코드 복사
COPY . .

# Streamlit 서버가 사용할 포트
EXPOSE 8501

# Streamlit 앱 실행
# --server.address=0.0.0.0 : 컨테이너 외부에서 접근 허용
# --server.headless=true   : 브라우저 자동 실행 비활성화 (서버 환경)
CMD ["streamlit", "run", "app.py", \
     "--server.port=8501", \
     "--server.address=0.0.0.0", \
     "--server.headless=true"]
