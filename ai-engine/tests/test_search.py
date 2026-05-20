from unittest.mock import MagicMock, patch

import pytest

from san_engine.core.exceptions import ContentValidationError
from san_engine.schemas.search import SearchRequest
from san_engine.services.search import create_search_embedding


def test_create_search_embedding_returns_embedding() -> None:
    with patch("san_engine.services.search.EmbeddingClient") as mock_cls:
        mock_client = MagicMock()
        mock_cls.return_value = mock_client
        mock_client.embed.return_value = [0.1, 0.2, 0.3]

        response = create_search_embedding(SearchRequest(query="  python async  "))

    assert response.embedding == [0.1, 0.2, 0.3]
    mock_client.embed.assert_called_once_with("python async")


def test_create_search_embedding_rejects_blank_query() -> None:
    with pytest.raises(ContentValidationError) as exc:
        create_search_embedding(SearchRequest(query="   "))

    assert exc.value.code == "missing_query"
