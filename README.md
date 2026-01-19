# AI 리서치 어시스턴트

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange.svg)

**OpenAI API를 활용한 전문 리서치 어시스턴트 애플리케이션**

</div>

---

## 📋 목차

- [프로젝트 소개](#-프로젝트-소개)
- [주요 기능](#-주요-기능)
- [요구사항](#-요구사항)
- [설치 방법](#-설치-방법)
- [사용 방법](#-사용-방법)
- [프로젝트 구조](#-프로젝트-구조)
- [설정](#-설정)
- [향후 계획](#-향후-계획)
- [라이선스](#-라이선스)

---

## 🎯 프로젝트 소개

AI 리서치 어시스턴트는 OpenAI의 GPT 모델을 활용하여 사용자의 리서치 요청을 처리하는 전문적인 대화형 AI 애플리케이션입니다. 대화 세션 관리, 대화 저장/로드, 대화 요약 등 다양한 기능을 제공하며, 안정적인 에러 처리와 재시도 로직을 통해 신뢰성 있는 서비스를 제공합니다.

### 핵심 특징

- 🤖 **전문 리서치 어시스턴트**: 정확하고 신뢰할 수 있는 정보 제공
- 💾 **대화 저장/로드**: JSON 형식으로 대화 히스토리 관리
- 📊 **대화 요약**: 긴 대화를 자동으로 요약
- 🔄 **자동 재시도**: 지수 백오프를 활용한 안정적인 API 호출
- 🛡️ **강화된 에러 처리**: 구체적인 예외 타입과 사용자 친화적 메시지
- ⚙️ **중앙 집중식 설정**: 모든 설정값을 한 곳에서 관리

---

## ✨ 주요 기능

### 1. 대화 세션 관리
- 대화 히스토리 자동 저장 및 관리
- 대화 횟수 추적
- 대화 상태 관리 (idle, responding, researching)

### 2. 대화 저장 및 로드
- JSON 형식으로 대화 저장
- 타임스탬프 기반 자동 파일명 생성
- 저장된 대화 복원 기능

### 3. 대화 요약
- 긴 대화를 자동으로 요약
- 최소 메시지 수 기반 요약 조건 확인
- 일관된 요약 품질을 위한 낮은 temperature 설정

### 4. 재시도 로직
- API 호출 실패 시 자동 재시도 (기본 3회)
- 지수 백오프를 통한 스마트한 재시도 간격
- 사용자에게 재시도 상태 알림

### 5. 에러 처리
- 커스텀 예외 클래스로 구체적인 오류 처리
- 사용자 친화적인 에러 메시지
- 상세한 로깅 (DEBUG, INFO, WARNING, ERROR)

### 6. 명령어 시스템
- `quit` / `exit` / `종료`: 프로그램 종료 (저장 옵션 포함)
- `save`: 현재 대화 저장
- `summary`: 대화 요약 보기

---

## 📦 요구사항

### Python 버전
- **Python 3.8 이상** (3.9+ 권장)

### 필수 패키지
- `openai >= 2.15.0`: OpenAI API 클라이언트
- `python-dotenv == 1.0.0`: 환경변수 관리

### API 키
- **OpenAI API 키** 필요 ([OpenAI Platform](https://platform.openai.com/)에서 발급)

---

## 🚀 설치 방법

### 1. 저장소 클론

```bash
git clone <repository-url>
cd AI_agent_lecture_01
```

### 2. 가상환경 생성

#### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. 패키지 설치

```bash
pip install -r requirements.txt
```

### 4. 환경변수 설정

프로젝트 루트 디렉토리에 `.env` 파일을 생성하고 다음 내용을 추가하세요:

```env
OPENAI_API_KEY=your_actual_api_key_here
```

> ⚠️ **주의**: `.env` 파일은 `.gitignore`에 포함되어 있어 Git에 커밋되지 않습니다. API 키를 안전하게 관리하세요.

---

## 💻 사용 방법

### 기본 실행

```bash
python main.py
```

### 실행 예시

```
============================================================
AI 리서치 어시스턴트에 오신 것을 환영합니다!
============================================================

사용 가능한 명령어:
  - quit / exit / 종료: 프로그램 종료
  - save: 현재 대화 저장
  - summary: 대화 요약 보기

============================================================

You: 안녕하세요!
------------------------------------------------------------
AI: 안녕하세요! 무엇을 도와드릴까요?
------------------------------------------------------------

You: Python에 대해 알려주세요
------------------------------------------------------------
AI: Python은 고수준 프로그래밍 언어로...
------------------------------------------------------------

You: save
✓ 대화가 저장되었습니다: data/conversation_20240115_143022.json

You: summary
============================================================
대화 요약
============================================================
사용자가 Python에 대해 질문했고, AI가 Python의 기본 개념과 특징에 대해 설명했습니다.
============================================================

You: quit
대화를 저장하시겠습니까? (y/n): y
✓ 대화가 저장되었습니다: data/conversation_20240115_143023.json
============================================================
대화를 종료합니다. 안녕히 가세요!
총 대화 횟수: 4회
============================================================
```

### 명령어 설명

| 명령어 | 설명 | 예시 |
|--------|------|------|
| `quit` / `exit` / `종료` | 프로그램 종료 | `quit` |
| `save` | 현재 대화를 JSON 파일로 저장 | `save` |
| `summary` | 현재 대화를 요약하여 출력 | `summary` |

---

## 📁 프로젝트 구조

```
AI_agent_lecture_01/
├── config/                    # 설정 파일
│   ├── prompts.py            # 프롬프트 템플릿 (시스템 메시지)
│   └── settings.py           # 애플리케이션 설정값
├── src/                       # 소스 코드
│   ├── __init__.py
│   ├── conversation_manager.py  # 대화 관리 클래스
│   └── test_connection.py    # 연결 테스트 (선택사항)
├── data/                      # 대화 저장 디렉토리 (자동 생성)
│   └── conversation_*.json  # 저장된 대화 파일
├── .env                       # 환경변수 (Git에 포함되지 않음)
├── .gitignore                 # Git 무시 파일
├── requirements.txt           # 패키지 의존성
├── main.py                    # 메인 실행 파일
├── README.md                  # 프로젝트 문서
└── IMPROVEMENTS.md            # 개선 사항 기록
```

### 주요 파일 설명

- **`main.py`**: 프로그램 진입점, 사용자 인터페이스 및 명령어 처리
- **`src/conversation_manager.py`**: 대화 세션 관리, API 호출, 저장/로드, 요약 기능
- **`config/prompts.py`**: 리서치 어시스턴트 시스템 메시지 및 프롬프트 템플릿
- **`config/settings.py`**: 모델명, temperature, 재시도 횟수 등 설정값
- **`data/`**: JSON 형식으로 저장된 대화 히스토리

---

## ⚙️ 설정

### 설정 파일 (`config/settings.py`)

애플리케이션의 주요 설정값을 중앙에서 관리합니다:

```python
# OpenAI API 설정
DEFAULT_MODEL = "gpt-4o-mini"          # 사용할 모델
DEFAULT_TEMPERATURE = 0.7              # 일반 대화용 temperature
SUMMARY_TEMPERATURE = 0.3              # 요약용 temperature
MAX_TOKENS = 1000                      # 최대 토큰 수

# 재시도 설정
MAX_RETRIES = 3                        # 최대 재시도 횟수
BASE_BACKOFF_SECONDS = 2               # 지수 백오프 기본 대기 시간

# 파일 설정
DATA_DIR = "data"                      # 대화 저장 디렉토리
SAVE_FORMAT = "%Y%m%d_%H%M%S"          # 파일명 타임스탬프 형식

# 요약 설정
MIN_MESSAGES_FOR_SUMMARY = 3           # 요약을 위한 최소 메시지 수
```

### 설정 변경 방법

1. `config/settings.py` 파일을 열어 원하는 설정값을 수정합니다.
2. 변경사항은 즉시 적용됩니다 (재시작 불필요).

---

## 🔮 향후 계획

### 2주차
- [ ] 대화 상태 판단을 LLM 기반으로 고도화
- [ ] 추가 명령어 구현 (예: `load`, `clear`)

### 3주차
- [ ] 웹 인터페이스 추가 (Flask/FastAPI)
- [ ] 대화 히스토리 검색 기능

### 4주차
- [ ] 멀티 에이전트 시스템 구현
- [ ] 도구 사용 기능 (Tool Calling)

### 5주차
- [ ] 벡터 데이터베이스 연동 (RAG)
- [ ] 실시간 스트리밍 응답

---

## 🐛 문제 해결

### API 키 오류
```
✗ API 키를 찾을 수 없습니다.
```
**해결 방법**: `.env` 파일에 `OPENAI_API_KEY`가 올바르게 설정되었는지 확인하세요.

### 패키지 설치 오류
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 대화 저장 실패
- `data/` 디렉토리 쓰기 권한 확인
- 디스크 공간 확인

---

## 📝 로깅

애플리케이션은 다음 위치에 로그를 저장합니다:

- **파일**: `conversation.log` (프로젝트 루트)
- **콘솔**: 표준 출력 (stdout)

로그 레벨:
- `DEBUG`: 상세 디버그 정보
- `INFO`: 일반 정보
- `WARNING`: 경고 메시지
- `ERROR`: 오류 메시지

---

## 🤝 기여

이 프로젝트는 교육 목적으로 개발되었습니다. 버그 리포트나 개선 제안은 이슈로 등록해주세요.

---

## 📄 라이선스

이 프로젝트는 [MIT License](LICENSE) 하에 배포됩니다.

```
MIT License

Copyright (c) 2024 AI Agent Lecture

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 📧 문의

프로젝트에 대한 질문이나 제안사항이 있으시면 이슈를 등록해주세요.

---

<div align="center">

**Made with ❤️ for AI Agent Lecture**

</div>
