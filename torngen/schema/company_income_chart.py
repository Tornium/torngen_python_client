import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .company_income_chart_day import CompanyIncomeChartDay
from .company_income_chart_totals import CompanyIncomeChartTotals


@dataclass
class CompanyIncomeChart(BaseSchema):
    """
    JSON object of `CompanyIncomeChart`.
    """

    totals: CompanyIncomeChartTotals
    chart: typing.List[CompanyIncomeChartDay]

    @staticmethod
    def parse(data):
        return CompanyIncomeChart(
            totals=BaseSchema.parse(data.get("totals"), CompanyIncomeChartTotals),
            chart=BaseSchema.parse(
                data.get("chart"), typing.List[CompanyIncomeChartDay]
            ),
        )
