from san_engine.core.exceptions import ContentValidationError
from san_engine.llms.embeddings import EmbeddingClient
from san_engine.schemas.search import SearchRequest, SearchResponse


def create_search_embedding(request: SearchRequest) -> SearchResponse:
    query = request.query.strip()
    if not query:
        raise ContentValidationError(code="missing_query", message="query 필드는 비어있을 수 없습니다.")

    embedding = EmbeddingClient().embed(query)
    return SearchResponse(embedding=embedding)
