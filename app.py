import json
import os
from flask import Flask, jsonify, render_template, abort

app = Flask(__name__)

# --- 1. 데이터 로드 헬퍼 함수 ---
# data/ 폴더에서 JSON 파일을 안전하게 읽어옵니다.
def load_data(page_name):
    """지정된 page_name에 해당하는 JSON 파일을 data/ 폴더에서 읽어옵니다."""
    # 파일 경로를 안전하게 조합합니다. (예: 'subject' -> 'data/subject.json')
    json_path = os.path.join('data', f'{page_name}.json')
    
    try:
        # 'utf-8' 인코딩으로 파일을 엽니다.
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        # 파일이 없으면 404 에러를 발생시킵니다.
        abort(404, description=f"Data file not found: {json_path}")
    except json.JSONDecodeError:
        # JSON 형식이 잘못되었으면 500 에러를 발생시킵니다.
        abort(500, description=f"Error decoding JSON from: {json_path}")

# --- 2. API 엔드포인트 (요구사항 3, 4) ---
# /api/<페이지명> 요청 시 JSON 데이터를 반환합니다.
@app.route('/api/<string:page_name>')
def get_api_data(page_name):
    """API 요청: JSON 데이터를 불러와 반환합니다."""
    data = load_data(page_name)
    return jsonify(data)

# --- 3. 웹 페이지 라우트 (요구사항 2, 6) ---
# 각 페이지 경로에 대해 HTML 템플릿을 렌더링합니다.

@app.route('/')
@app.route('/main')
def main_page():
    """메인 페이지"""
    data = load_data('main')
    # main.html 템플릿에 'data' 변수를 전달합니다.
    return render_template('main.html', data=data)

@app.route('/subject')
def subject_page():
    """작품 주제 페이지"""
    data = load_data('subject')
    return render_template('subject.html', data=data)

@app.route('/rationale')
def rationale_page():
    """실용적 근거 페이지"""
    data = load_data('rationale')
    return render_template('rationale.html', data=data)

@app.route('/features')
def features_page():
    """핵심 기능 페이지"""
    data = load_data('features')
    return render_template('features.html', data=data)

@app.route('/environment')
def environment_page():
    """구현 환경 페이지"""
    data = load_data('environment')
    return render_template('environment.html', data=data)

@app.route('/team')
def team_page():
    """팀 구성 페이지"""
    data = load_data('team')
    return render_template('team.html', data=data)

# --- 4. (선택 사항) 404 에러 핸들러 ---
@app.errorhandler(404)
def page_not_found(e):
    """존재하지 않는 페이지에 대한 커스텀 404 페이지"""
    # 404.html 템플릿이 필요합니다.
    return render_template('404.html'), 404

# --- 5. 앱 실행 ---
if __name__ == '__main__':
    # host='0.0.0.0'은 Docker 컨테이너 내부에서 외부 접속을 허용하기 위해 필요합니다.
    app.run(host='0.0.0.0', port=5000, debug=True)