from unittest.mock import AsyncMock, patch

import pytest

from san_engine.core.config import get_settings
from san_engine.schemas.recommend import GitHubStarsRecommendRequest
from san_engine.services.recommend import (
    _is_recommendable_result,
    _rank_recommendation_results,
    _search_tavily,
    recommend_github_stars,
)


@pytest.mark.asyncio
async def test_github_stars_recommend_returns_urls() -> None:
    repositories = [
        {
            "name": "fastapi",
            "description": "FastAPI framework",
            "topics": ["python", "api"],
            "language": "Python",
        }
    ]
    searched_urls = [
        "https://fastapi.tiangolo.com/tutorial/first-steps/",
        "https://docs.python.org/3/tutorial/",
    ]

    with patch(
        "san_engine.services.recommend._fetch_starred_repositories",
        new=AsyncMock(return_value=repositories),
    ), patch(
        "san_engine.services.recommend._generate_search_query",
        new=AsyncMock(return_value="python fastapi backend API design guide"),
    ), patch(
        "san_engine.services.recommend._search_tavily",
        new=AsyncMock(return_value=searched_urls),
    ):
        response = await recommend_github_stars(
            GitHubStarsRecommendRequest(github_username="octocat", limit=2)
        )

    assert response.model_dump() == {
        "recommendations": [
            {
                "input_type": "url",
                "content": "https://fastapi.tiangolo.com/tutorial/first-steps/",
            },
            {
                "input_type": "url",
                "content": "https://docs.python.org/3/tutorial/",
            },
        ]
    }


def test_low_quality_tavily_results_are_filtered() -> None:
    blocked_results = [
        {
            "url": "https://www.scribd.com/document/915339899/Backend-Interview-Guide",
            "title": "Backend Interview Guide",
        },
        {
            "url": "https://codesignal.com/learn/paths/four-week-coding-interview-prep-in-java",
            "title": "Coding interview prep in Java",
        },
        {
            "url": "https://www.amazon.com/Backend-Java-Interview-Questions-Complete/dp/B0GS3P364H",
            "title": "Backend Java Interview Questions",
        },
        {
            "url": "https://www.techinterviewhandbook.org/algorithms/study-cheatsheet/",
            "title": "Algorithms study cheatsheet",
        },
        {
            "url": "https://medium.com/@author/java-backend-development-roadmap",
            "title": "Java backend development roadmap",
        },
        {
            "url": "https://blog.stackademic.com/java-backend-roadmap",
            "title": "Java backend roadmap",
        },
        {
            "url": "https://www.linkedin.com/posts/user_must-know-backend-engineering-topics",
            "title": "Must know backend engineering topics",
        },
        {
            "url": "https://example.com/java-backend-complete-guide",
            "title": "Java backend complete guide for beginners",
        },
        {
            "url": "https://www.almabetter.com/bytes/articles/backend-technologies",
            "title": "Backend technologies",
        },
        {
            "url": "https://github.com/zhashkevych/awesome-backend",
            "title": "Awesome Backend",
        },
        {
            "url": "https://flatironschool.com/blog/what-is-software-engineering-front-end-vs-back-end-explained/",
            "title": "What is software engineering? Front-end vs Back-end explained",
        },
        {
            "url": "https://www.reddit.com/r/ExperiencedDevs/comments/1jgod64/example/",
            "title": "Experienced devs discussion",
        },
        {
            "url": "https://www2.nsru.ac.th/tung/java_doc/Core%20Java%20Volume%20I.pdf",
            "title": "Core Java Volume I PDF",
        },
        {
            "url": "https://www.sietk.org/downloads/javabook.pdf",
            "title": "Java book PDF",
        },
        {
            "url": "https://en.wikipedia.org/wiki/Java_(programming_language)",
            "title": "Java programming language",
        },
        {
            "url": "https://www.facebook.com/61571591542566/posts/software-architect-knowledge-map/",
            "title": "Software architect knowledge map",
        },
        {
            "url": "https://www.scaler.com/topics/software-engineering/java-back-end-developer/",
            "title": "Java back end developer",
        },
    ]
    allowed_result = {
        "url": "https://docs.spring.io/spring-framework/reference/web.html",
        "title": "Spring Framework Web Documentation",
    }

    assert [_is_recommendable_result(item) for item in [*blocked_results, allowed_result]] == [
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        True,
    ]


def test_recommendation_results_prioritize_authoritative_sources() -> None:
    results = [
        {
            "url": "https://example.com/backend-patterns",
            "title": "Backend patterns",
        },
        {
            "url": "https://docs.spring.io/spring-framework/reference/web.html",
            "title": "Spring Framework Web Documentation",
        },
        {
            "url": "https://martinfowler.com/articles/microservices.html",
            "title": "Microservices architecture article",
        },
    ]

    assert _rank_recommendation_results(results) == [
        "https://docs.spring.io/spring-framework/reference/web.html",
        "https://martinfowler.com/articles/microservices.html",
        "https://example.com/backend-patterns",
    ]


@pytest.mark.asyncio
async def test_tavily_search_requests_wider_candidate_pool(monkeypatch) -> None:
    captured_payload = {}

    class FakeResponse:
        status_code = 200

        def json(self) -> dict:
            return {
                "results": [
                    {
                        "url": "https://docs.spring.io/spring-framework/reference/web.html",
                        "title": "Spring Framework Web Documentation",
                    }
                ]
            }

    class FakeAsyncClient:
        def __init__(self, timeout: float) -> None:
            self.timeout = timeout

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc, traceback) -> bool:
            return False

        async def post(self, url: str, json: dict):
            captured_payload.update(json)
            return FakeResponse()

    monkeypatch.setenv("TAVILY_API_KEY", "test-key")
    get_settings.cache_clear()
    monkeypatch.setattr("san_engine.services.recommend.httpx.AsyncClient", FakeAsyncClient)

    try:
        urls = await _search_tavily("spring backend architecture best practices", limit=5)
    finally:
        get_settings.cache_clear()

    assert urls == ["https://docs.spring.io/spring-framework/reference/web.html"]
    assert captured_payload["max_results"] == 20
    assert "reddit.com" in captured_payload["exclude_domains"]
