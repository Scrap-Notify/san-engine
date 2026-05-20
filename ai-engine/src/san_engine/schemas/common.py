from enum import StrEnum


# StrEnum을 사용해 JSON 직렬화 시 "InputType.url"이 아닌 "url" 문자열로 출력되게 한다.
class InputType(StrEnum):
    url = "url"
    text = "text"
    image = "image"
