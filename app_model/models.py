"""Small domain model used to represent one country's COVID-19 statistics."""
from dataclasses import dataclass
from typing import Any, Mapping


@dataclass
class CountryRecord:
    country: str
    continent: str
    cases: int
    deaths: int
    recovered: int
    population: int

    @classmethod
    def from_mapping(cls, row: Mapping[str, Any]):
        """Build a CountryRecord object from one pandas row or dictionary."""
        def number(value):
            try:
                return int(float(value))
            except (TypeError, ValueError):
                return 0
        return cls(
            country=str(row.get("country", "Unknown")),
            continent=str(row.get("continent", "Unknown")),
            cases=number(row.get("cases", 0)),
            deaths=number(row.get("deaths", 0)),
            recovered=number(row.get("recovered", 0)),
            population=number(row.get("population", 0)),
        )

    @property
    def fatality_rate(self):
        """Return deaths as a percentage of reported cases, avoiding division by zero."""
        return (self.deaths / self.cases * 100) if self.cases > 0 else 0.0

    def to_dict(self):
        return {
            "country": self.country,
            "continent": self.continent,
            "cases": self.cases,
            "deaths": self.deaths,
            "recovered": self.recovered,
            "population": self.population,
            "fatality_rate_percent": round(self.fatality_rate, 2),
        }
