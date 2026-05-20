# SAN AI Engine

SAN 서비스의 AI 엔진 패키지입니다.

FastAPI HTTP API 레이어는 포함하지 않고, 전처리, LLM 호출, 분석, 검색 임베딩, 카드/TIL/퀴즈 생성, 추천 로직만 제공합니다.

## 설치

```bash
pip install .
```

개발 환경에서는 `uv`를 사용할 수 있습니다.

```bash
uv sync
```

## 환경 변수

```bash
cp .env.example .env
```

| 변수 | 설명 | 기본값 |
| --- | --- | --- |
| `APP_ENV` | 실행 환경. `local`, `test`에서는 OpenAI 키 필수 검증을 건너뜁니다. | `local` |
| `LOG_LEVEL` | 로그 레벨 | `INFO` |
| `OPENAI_API_KEY` | OpenAI API 키 | - |
| `OPENAI_BASE_URL` | OpenAI API Base URL | `https://api.openai.com/v1` |
| `OPENAI_MODEL` | 채팅 모델 | `gpt-5.2` |
| `OPENAI_TIMEOUT` | OpenAI 요청 타임아웃 | `180` |
| `OPENAI_EMBEDDING_MODEL` | 임베딩 모델 | `text-embedding-3-small` |
| `GITHUB_API_BASE_URL` | GitHub API Base URL | `https://api.github.com` |
| `GITHUB_API_TOKEN` | GitHub API 토큰 | - |
| `GITHUB_TIMEOUT` | GitHub API 요청 타임아웃 | `10` |
| `TAVILY_API_KEY` | Tavily API 키 | - |
| `TAVILY_API_URL` | Tavily Search API URL | `https://api.tavily.com/search` |
| `TAVILY_TIMEOUT` | Tavily 요청 타임아웃 | `15` |

## 사용 예시

```python
import asyncio

from san_engine.schemas.common import InputType
from san_engine.services.analyzer import analyze


async def main() -> None:
    result = await analyze(InputType.text, "React 상태 관리는 화면 정보를 일관되게 다루기 위한 핵심 개념이다.")
    print(result.title)


asyncio.run(main())
```

## 검증

```bash
uv run ruff check .
uv run pytest
```

`OPENAI_API_KEY`가 없으면 외부 API를 실제 호출하는 테스트는 자동으로 스킵됩니다.

## 라이선스

라이선스 파일은 `san-engine` 저장소 정책에 맞춰 추가해야 합니다.
