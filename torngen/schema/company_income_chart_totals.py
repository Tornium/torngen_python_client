import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .company_income_chart_stock import CompanyIncomeChartStock


@dataclass
class CompanyIncomeChartTotals(BaseSchema):
    """
    JSON object of `CompanyIncomeChartTotals`.
    """

    stock: typing.List[CompanyIncomeChartStock]
    income: int
    amount: int

    @staticmethod
    def parse(data):
        return CompanyIncomeChartTotals(
            stock=BaseSchema.parse(
                data.get("stock"), typing.List[CompanyIncomeChartStock]
            ),
            income=BaseSchema.parse(data.get("income"), int),
            amount=BaseSchema.parse(data.get("amount"), int),
        )
