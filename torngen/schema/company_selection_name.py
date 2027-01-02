import typing

CompanySelectionName = (
    str
    | typing.Literal[
        "applications",
        "companies",
        "employees",
        "incomechart",
        "news",
        "profile",
        "stock",
        "lookup",
        "timestamp",
    ]
)
