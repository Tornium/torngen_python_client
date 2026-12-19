import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .company_stock_id import CompanyStockId


@dataclass
class CompanyIncomeChartStock(BaseSchema):
    """
    JSON object of `CompanyIncomeChartStock`.
    """

    income: int
    id: CompanyStockId
    amount: int

    @staticmethod
    def parse(data):
        return CompanyIncomeChartStock(
            income=BaseSchema.parse(data.get("income"), int),
            id=BaseSchema.parse(data.get("id"), CompanyStockId),
            amount=BaseSchema.parse(data.get("amount"), int),
        )
