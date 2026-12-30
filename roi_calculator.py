#!/usr/bin/env python3
"""
FLAREPAK Packaging Automation ROI & Payback Calculator (Open Engineering Reference)
Interactive Web Version: https://www.flarepak.com/roi-calculator/
Full Machine Catalog (95+ Models): https://www.flarepak.com/machines/
"""

from dataclasses import dataclass


@dataclass
class AutomationScenario:
    name: str
    machine_exw_usd: float
    shipping_import_usd: float
    manual_packers_replaced: float
    hourly_wage_usd: float
    hours_per_day: float = 8.0
    working_days_per_month: int = 22
    monthly_power_consumables_usd: float = 45.0

    @property
    def total_capex_usd(self) -> float:
        return self.machine_exw_usd + self.shipping_import_usd

    @property
    def monthly_labor_savings_usd(self) -> float:
        return self.manual_packers_replaced * self.hourly_wage_usd * self.hours_per_day * self.working_days_per_month

    @property
    def net_monthly_savings_usd(self) -> float:
        return max(0.0, self.monthly_labor_savings_usd - self.monthly_power_consumables_usd)

    @property
    def payback_months(self) -> float:
        if self.net_monthly_savings_usd <= 0:
            return float("inf")
        return self.total_capex_usd / self.net_monthly_savings_usd

    @property
    def first_year_net_gain_usd(self) -> float:
        return (self.net_monthly_savings_usd * 12.0) - self.total_capex_usd


BENCHMARKS = [
    AutomationScenario("DZ-600/2S Double-Chamber Vacuum (US/EU Meat & Food)", 1488, 650, 1.5, 18.0),
    AutomationScenario("FL-40EI All-Electric Courier Bagger (3PL Warehouse)", 1588, 520, 2.0, 19.0),
    AutomationScenario("Dual-Head Pneumatic Piston Filler (Cosmetics/Sauces)", 980, 380, 1.2, 16.0),
    AutomationScenario("FXJ-5050Z Carton Sealer + MH-101A Strapper Line", 1290, 490, 1.5, 17.5),
]


if __name__ == "__main__":
    print(f"{'Scenario':<54} | {'CapEx':>8} | {'Net/Mo':>8} | {'Payback':>8} | {'Yr-1 Gain':>10}")
    print("-" * 100)
    for sc in BENCHMARKS:
        print(
            f"{sc.name:<54} | ${sc.total_capex_usd:>7,.0f} | ${sc.net_monthly_savings_usd:>7,.0f} | "
            f"{sc.payback_months:>5.2f} mo | ${sc.first_year_net_gain_usd:>9,.0f}"
        )
    print("\nFactory FAT Videos: https://www.flarepak.com/videos/")
    print("Interactive Calculator: https://www.flarepak.com/roi-calculator/")
