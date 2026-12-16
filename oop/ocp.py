from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class FinancialEntry:
    account: str
    amount: Decimal


class MySqlRepo:
    def fetch_entries(self, year: int) -> list[FinancialEntry]:
        return [
            FinancialEntry("Sales", Decimal("12500.00")),
            FinancialEntry("Rent", Decimal("-3000.00")),
            FinancialEntry("Salaries", Decimal("-7200.00")),
            FinancialEntry("Consulting", Decimal("1800.50")),
        ]


# ---------- Strategy ----------
class Renderer(ABC):
    @abstractmethod
    def render(self, entries: list[FinancialEntry], total: Decimal) -> str: ...


class WebRenderer(Renderer):
    def render(self, entries, total):
        lines = ["[web]"]
        for e in entries:
            lines.append(f"{e.account}: {e.amount}")
        lines.append(f"TOTAL: {total}")
        return "\n".join(lines)


class PrintRenderer(Renderer):
    def render(self, entries, total):
        lines = ["[print]"]
        for e in entries:
            lines.append(f"{e.account}: {e.amount}")
        lines.append(f"TOTAL: {total}")
        return "\n".join(lines)


# ---------- Factory Method ----------
class FinancialReportService(ABC):
    def __init__(self):
        self.repo = MySqlRepo()

    @abstractmethod
    def create_renderer(self) -> Renderer: ...  # the factory method

    def generate(self, year: int) -> str:
        entries = self.repo.fetch_entries(year)
        total = sum(e.amount for e in entries)
        renderer = self.create_renderer()
        return renderer.render(entries, total)


class WebReportService(FinancialReportService):
    def create_renderer(self) -> Renderer:
        return WebRenderer()


class PrintReportService(FinancialReportService):
    def create_renderer(self) -> Renderer:
        return PrintRenderer()


if __name__ == "__main__":
    print(WebReportService().generate(2026))
    print()
    print(PrintReportService().generate(2026))
