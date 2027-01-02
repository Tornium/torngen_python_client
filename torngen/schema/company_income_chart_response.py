import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .company_income_chart import CompanyIncomeChart


@dataclass
class CompanyIncomeChartResponse(BaseSchema):
    """
    JSON object of `CompanyIncomeChartResponse`.
    """

    incomechart: CompanyIncomeChart

    @staticmethod
    def parse(data):
        return CompanyIncomeChartResponse(
            incomechart=BaseSchema.parse(data.get("incomechart"), CompanyIncomeChart),
        )
