import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .company_income_chart_stock import CompanyIncomeChartStock


@dataclass
class CompanyIncomeChartDay(BaseSchema):
    """
    JSON object of `CompanyIncomeChartDay`.
    """

    timestamp: int
    stock: typing.List[CompanyIncomeChartStock]
    income: int

    @staticmethod
    def parse(data):
        return CompanyIncomeChartDay(
            timestamp=BaseSchema.parse(data.get("timestamp"), int),
            stock=BaseSchema.parse(
                data.get("stock"), typing.List[CompanyIncomeChartStock]
            ),
            income=BaseSchema.parse(data.get("income"), int),
        )
