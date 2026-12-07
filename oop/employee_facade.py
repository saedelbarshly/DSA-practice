from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Protocol

_CENTS = Decimal("0.01")


@dataclass(frozen=True)
class EmployeeData:
    """Data class for representing employee information."""
    id: int
    name: str
    department: str
    overtime_hours: int
    non_overtime_hours: int
    rate: Decimal

    def __post_init__(self) -> None:
        if self.overtime_hours < 0:
            raise ValueError("overtime_hours must not be negative")
        if self.non_overtime_hours < 0:
            raise ValueError("non_overtime_hours must not be negative")
        if not isinstance(self.rate, Decimal):
            raise TypeError("rate must be a Decimal, e.g. Decimal('20.00')")
        if self.rate < 0:
            raise ValueError("rate must not be negative")


class EmployeeRepository(Protocol):
    """Anything that can store employee data (database, file, memory...)."""

    def save(self, employee: EmployeeData) -> None: ...


class InMemoryEmployeeRepository:
    """Simple repository that keeps employees in a dict, keyed by id."""

    def __init__(self) -> None:
        self._employees: dict[int, EmployeeData] = {}

    def save(self, employee: EmployeeData) -> None:
        self._employees[employee.id] = employee

    def get(self, employee_id: int) -> EmployeeData | None:
        return self._employees.get(employee_id)


class _HoursReport:
    """Class for calculating total hours worked by an employee."""

    def __init__(self, employee_data: EmployeeData):
        self._employee_data = employee_data

    def total_hours(self) -> int:
        return self._regular_hours() + self._employee_data.overtime_hours

    def report(self) -> str:
        return (
            f"Regular hours: {self._regular_hours()}\n"
            f"Overtime hours: {self._employee_data.overtime_hours}\n"
            f"Total hours: {self.total_hours()}"
        )

    def _regular_hours(self) -> int:
        """Calculate regular hours worked by the employee."""
        return self._employee_data.non_overtime_hours


class _SalaryReport:
    """Class for calculating an employee's pay, overtime included."""

    _OVERTIME_MULTIPLIER = Decimal("1.5")

    def __init__(self, employee_data: EmployeeData):
        self._employee_data = employee_data

    def calculate_pay(self) -> Decimal:
        return self._regular_pay() + self._overtime_pay()

    def report(self) -> str:
        regular = self._employee_data.non_overtime_hours
        overtime = self._employee_data.overtime_hours
        rate = self._employee_data.rate
        multiplier = self._OVERTIME_MULTIPLIER
        return (
            f"Regular:  {regular} h x {rate} = {self._regular_pay()}\n"
            f"Overtime: {overtime} h x {self._overtime_rate()} "
            f"({rate} x {multiplier}) = {self._overtime_pay()}\n"
            f"Payroll:  {self.calculate_pay()}"
        )

    def _overtime_rate(self) -> Decimal:
        return (self._employee_data.rate * self._OVERTIME_MULTIPLIER).quantize(
            _CENTS, rounding=ROUND_HALF_UP)

    def _regular_pay(self) -> Decimal:
        pay = self._employee_data.non_overtime_hours * self._employee_data.rate
        return pay.quantize(_CENTS, rounding=ROUND_HALF_UP)

    def _overtime_pay(self) -> Decimal:
        pay = self._employee_data.overtime_hours * self._overtime_rate()
        return pay.quantize(_CENTS, rounding=ROUND_HALF_UP)


class _EmployeeSaver:
    """Class for saving an employee through a repository."""

    def __init__(self,
                 employee_data: EmployeeData,
                 repository: EmployeeRepository):
        self._employee_data = employee_data
        self._repository = repository

    def save(self) -> None:
        self._repository.save(self._employee_data)


class EmployeeFacade:
    """Single entry point for hours, salary and saving of one employee."""

    def __init__(self,
                 employee_data: EmployeeData,
                 repository: EmployeeRepository):
        self._hours_reporter = _HoursReport(employee_data=employee_data)
        self._salary_reporter = _SalaryReport(employee_data=employee_data)
        self._saver = _EmployeeSaver(employee_data=employee_data,
                                     repository=repository)

    def total_hours(self) -> int:
        return self._hours_reporter.total_hours()

    def calculate_pay(self) -> Decimal:
        return self._salary_reporter.calculate_pay()

    def send_hours_report(self) -> None:
        print(self._hours_reporter.report())

    def send_salary_report(self) -> None:
        print(self._salary_reporter.report())

    def save_employee(self) -> None:
        self._saver.save()


if __name__ == "__main__":
    repository = InMemoryEmployeeRepository()
    emp = EmployeeFacade(
        EmployeeData(
            id=1,
            name="Elsaed",
            department="SWE",
            overtime_hours=5,
            non_overtime_hours=40,
            rate=Decimal("20.00")),
        repository=repository)

    emp.save_employee()
    print(f"Saved: {repository.get(1)}")
    emp.send_hours_report()
    emp.send_salary_report()
