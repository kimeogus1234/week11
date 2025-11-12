# 1. 기본 이미지 선택 (파이썬 3.10 슬림 버전)
FROM python:3.10-slim

# 2. 작업 디렉토리 설정
WORKDIR /app

# 3. requirements.txt 파일을 먼저 복사하고 라이브러리 설치
# (파일이 변경되지 않으면 이 단계는 캐시를 사용해 빌드 속도 향상)
COPY requirements.txt .
RUN pip install --no-cache-dir --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

# 4. 나머지 프로젝트 파일 전체 복사
COPY . .

# 5. Flask가 사용할 포트(app.py에서 설정한 5000번) 노출
EXPOSE 5000

# 6. 애플리케이션 실행
# (app.py에서 host='0.0.0.0'로 설정했기 때문에 컨테이너 외부에서 접근 가능)
CMD ["python", "app.py"]