class AIProcessingError(Exception):
    """LLM 호출, 임베딩 생성 등 AI 처리 단계에서 발생하는 오류."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


class ContentValidationError(Exception):
    """입력값 검증 실패(빈 값, 잘못된 URL 등) 시 발생하는 오류."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


class ResourceNotFoundError(Exception):
    """요청한 외부 리소스를 찾을 수 없을 때 발생하는 오류."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
