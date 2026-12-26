import typing

ForumSelectionName = (
    str
    | typing.Literal[
        "categories", "posts", "search", "thread", "threads", "lookup", "timestamp"
    ]
)
