# SAN Engine

SAN 서비스군에서 공통으로 사용할 엔진 모듈을 모아두는 저장소입니다.

각 엔진은 언어와 빌드 도구가 다를 수 있으므로 루트에는 특정 런타임의 프로젝트 파일을 두지 않고, 엔진별 디렉터리 안에서 독립적으로 관리합니다.

## Engines

| 디렉터리 | 설명 | 설치/검증 |
| --- | --- | --- |
| `ai-engine/` | AI 전처리, LLM 호출, 분석, 검색 임베딩, 카드/TIL/퀴즈 생성, 추천 엔진 | `cd ai-engine && uv run pytest` |

## AI Engine 설치

루트에서 로컬 패키지로 설치할 수 있습니다.

```bash
pip install ./ai-engine
```

개발 검증은 엔진 디렉터리 안에서 실행합니다.

```bash
cd ai-engine
uv run ruff check .
uv run pytest
```
