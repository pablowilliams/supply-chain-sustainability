# gri_metrics_processor.py
# Comprehensive GRI framework analysis module for mining sustainability assessment

import pandas as pd
import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum
from datetime import datetime

class GRICategory(Enum):
    """GRI Standards categories relevant to mining sustainability analysis."""
    EMISSIONS = "GRI_305"
    ENERGY = "GRI_302"
    WASTE = "GRI_306"
    BIODIVERSITY = "GRI_304"
    SUPPLIER = "GRI_308"
    COMMUNITY = "GRI_413"

@dataclass
class GRIMetric:
    """Individual GRI metric with metadata and validation."""
    company: str
    year: int
    category: GRICategory
    metric_name: str
    value: float
    unit: str
    data_source: str
    verified: bool = False
    notes: str = ""
    
    def __post_init__(self):
        if self.year < 2000 or self.year > datetime.now().year:
            raise ValueError(f"Invalid year: {self.year}")
        if self.value < 0 and "reduction" not in self.metric_name.lower():
            raise ValueError(f"Unexpected negative value for {self.metric_name}")

@dataclass
class EmissionsProfile:
    """GRI 305 Emissions data structure."""
    scope_1: float  # Direct emissions (Mt CO2e)
    scope_2: float  # Indirect energy emissions (Mt CO2e)
    scope_3: Optional[float] = None  # Value chain emissions
    intensity: Optional[float] = None  # Per unit production
    
    @property
    def total_scope_1_2(self) -> float:
        return self.scope_1 + self.scope_2
    
    def calculate_reduction(self, baseline: 'EmissionsProfile') -> Dict[str, float]:
        """Calculate percentage reduction from baseline."""
        return {
            "scope_1_reduction": ((baseline.scope_1 - self.scope_1) / baseline.scope_1) * 100,
            "scope_2_reduction": ((baseline.scope_2 - self.scope_2) / baseline.scope_2) * 100,
            "total_reduction": ((baseline.total_scope_1_2 - self.total_scope_1_2) / baseline.total_scope_1_2) * 100
        }

@dataclass
class ResourceManagementProfile:
    """GRI 306 Waste and water management data structure."""
    waste_diversion_rate: float  # Percentage
    water_recycled: float  # Billion litres
    hazardous_waste: float  # Tonnes
    tailings_volume: Optional[float] = None
    
    def calculate_efficiency_score(self, production_volume: float) -> float:
        """Compute normalised resource efficiency score."""
        waste_component = self.waste_diversion_rate / 100
        water_component = min(self.water_recycled / 10, 1.0)
        intensity = 1 / (1 + np.log(max(production_volume, 1)))
        return (0.5 * waste_component + 0.5 * water_component) * (1 + intensity)

@dataclass
class BiodiversityProfile:
    """GRI 304 Biodiversity and land management data structure."""
    land_disturbed: float  # Hectares
    land_rehabilitated: float  # Hectares
    protected_areas_affected: int
    biodiversity_action_plans: List[str] = field(default_factory=list)
    
    @property
    def rehabilitation_ratio(self) -> float:
        if self.land_disturbed == 0:
            return 0
        return self.land_rehabilitated / self.land_disturbed

@dataclass
class SupplierEngagementProfile:
    """GRI 308 Supplier environmental assessment data structure."""
    compliance_rate: float  # Percentage
    audits_conducted: int
    local_supplier_percentage: float
    blockchain_enabled: bool = False
    
    def calculate_engagement_score(self) -> float:
        """Compute supplier engagement quality score."""
        compliance_component = self.compliance_rate / 100
        local_component = self.local_supplier_percentage / 100
        tech_bonus = 0.1 if self.blockchain_enabled else 0
        audit_intensity = min(self.audits_conducted / 1000, 0.2)
        return compliance_component * 0.4 + local_component * 0.3 + audit_intensity + tech_bonus

@dataclass
class CommunityImpactProfile:
    """GRI 413 Community engagement and impact data structure."""
    total_investment: float  # USD millions
    training_participants: int
    healthcare_projects: int
    microfinance_support: float  # USD millions
    grievances_resolved: int
    
    def calculate_impact_intensity(self, operating_sites: int) -> Dict[str, float]:
        """Compute per-site impact metrics."""
        return {
            "investment_per_site": self.total_investment / max(operating_sites, 1),
            "training_per_site": self.training_participants / max(operating_sites, 1),
            "healthcare_per_site": self.healthcare_projects / max(operating_sites, 1)
        }


class GRIAnalysisEngine:
    """
    Comprehensive GRI framework analysis engine for comparative sustainability assessment.
    Supports multi-company, multi-year analysis with normalisation and benchmarking.
    """
    
    def __init__(self):
        self.companies: Dict[str, Dict] = {}
        self.metrics: List[GRIMetric] = []
        self.benchmarks: Dict[str, float] = {}
    
    def register_company(
        self, 
        name: str, 
        operating_sites: int,
        annual_revenue: float,
        annual_production: float
    ) -> None:
        """Register a company for analysis with normalisation factors."""
        self.companies[name] = {
            "sites": operating_sites,
            "revenue": annual_revenue,
            "production": annual_production
        }
    
    def add_emissions_data(
        self,
        company: str,
        year: int,
        profile: EmissionsProfile,
        source: str
    ) -> None:
        """Add emissions data for a company-year combination."""
        self.metrics.append(GRIMetric(
            company=company,
            year=year,
            category=GRICategory.EMISSIONS,
            metric_name="scope_1_emissions",
            value=profile.scope_1,
            unit="Mt CO2e",
            data_source=source
        ))
        self.metrics.append(GRIMetric(
            company=company,
            year=year,
            category=GRICategory.EMISSIONS,
            metric_name="scope_2_emissions",
            value=profile.scope_2,
            unit="Mt CO2e",
            data_source=source
        ))
    
    def add_resource_data(
        self,
        company: str,
        year: int,
        profile: ResourceManagementProfile,
        source: str
    ) -> None:
        """Add resource management data for a company-year combination."""
        self.metrics.append(GRIMetric(
            company=company,
            year=year,
            category=GRICategory.WASTE,
            metric_name="waste_diversion_rate",
            value=profile.waste_diversion_rate,
            unit="percent",
            data_source=source
        ))
        self.metrics.append(GRIMetric(
            company=company,
            year=year,
            category=GRICategory.WASTE,
            metric_name="water_recycled",
            value=profile.water_recycled,
            unit="billion_litres",
            data_source=source
        ))
    
    def compute_comparative_analysis(self) -> pd.DataFrame:
        """
        Generate comprehensive comparative analysis across all registered companies.
        Returns DataFrame with normalised metrics for cross-company comparison.
        """
        results = []
        
        for company, info in self.companies.items():
            company_metrics = [m for m in self.metrics if m.company == company]
            
            for metric in company_metrics:
                normalised_value = metric.value
                
                # Apply revenue normalisation for absolute metrics
                if metric.unit in ["Mt CO2e", "billion_litres", "tonnes"]:
                    normalised_value = metric.value / info["revenue"] * 1000
                
                results.append({
                    "company": company,
                    "year": metric.year,
                    "category": metric.category.value,
                    "metric": metric.metric_name,
                    "raw_value": metric.value,
                    "normalised_value": normalised_value,
                    "unit": metric.unit,
                    "source": metric.data_source
                })
        
        return pd.DataFrame(results)
    
    def calculate_decadal_progress(
        self, 
        company: str
    ) -> Dict[str, Dict[str, float]]:
        """
        Calculate progress metrics between 2013 and 2023 for specified company.
        """
        company_metrics = [m for m in self.metrics if m.company == company]
        
        progress = {}
        metric_names = set(m.metric_name for m in company_metrics)
        
        for metric_name in metric_names:
            baseline = next(
                (m.value for m in company_metrics 
                 if m.metric_name == metric_name and m.year == 2013), 
                None
            )
            current = next(
                (m.value for m in company_metrics 
                 if m.metric_name == metric_name and m.year == 2023), 
                None
            )
            
            if baseline is not None and current is not None:
                progress[metric_name] = {
                    "baseline_2013": baseline,
                    "current_2023": current,
                    "absolute_change": current - baseline,
                    "percentage_change": ((current - baseline) / baseline) * 100
                }
        
        return progress
    
    def generate_benchmark_comparison(
        self,
        industry_benchmarks: Dict[str, float]
    ) -> pd.DataFrame:
        """
        Compare company metrics against industry benchmarks.
        """
        self.benchmarks = industry_benchmarks
        comparisons = []
        
        for company in self.companies:
            latest_metrics = [
                m for m in self.metrics 
                if m.company == company and m.year == 2023
            ]
            
            for metric in latest_metrics:
                benchmark_key = f"{metric.category.value}_{metric.metric_name}"
                if benchmark_key in self.benchmarks:
                    benchmark = self.benchmarks[benchmark_key]
                    variance = ((metric.value - benchmark) / benchmark) * 100
                    
                    comparisons.append({
                        "company": company,
                        "metric": metric.metric_name,
                        "company_value": metric.value,
                        "benchmark": benchmark,
                        "variance_pct": variance,
                        "above_benchmark": metric.value > benchmark
                    })
        
        return pd.DataFrame(comparisons)


def main():
    """Demonstrate GRI analysis capabilities with sample data."""
    
    # Initialise analysis engine
    engine = GRIAnalysisEngine()
    
    # Register companies
    engine.register_company(
        name="Rio Tinto",
        operating_sites=37,
        annual_revenue=54.0,  # USD billions
        annual_production=330  # Million tonnes
    )
    
    engine.register_company(
        name="Lundin Mining",
        operating_sites=7,
        annual_revenue=2.9,
        annual_production=45
    )
    
    # Add 2013 emissions data
    engine.add_emissions_data(
        company="Rio Tinto",
        year=2013,
        profile=EmissionsProfile(scope_1=35.0, scope_2=12.0),
        source="Annual Report 2013"
    )
    
    engine.add_emissions_data(
        company="Lundin Mining",
        year=2013,
        profile=EmissionsProfile(scope_1=10.0, scope_2=3.2),
        source="Sustainability Report 2013"
    )
    
    # Add 2023 emissions data
    engine.add_emissions_data(
        company="Rio Tinto",
        year=2023,
        profile=EmissionsProfile(scope_1=28.0, scope_2=9.0),
        source="Annual Report 2023"
    )
    
    engine.add_emissions_data(
        company="Lundin Mining",
        year=2023,
        profile=EmissionsProfile(scope_1=8.5, scope_2=2.6),
        source="Sustainability Report 2023"
    )
    
    # Generate comparative analysis
    comparison_df = engine.compute_comparative_analysis()
    print("Comparative Analysis Results:")
    print(comparison_df.to_string(index=False))
    
    # Calculate decadal progress
    print("\nRio Tinto Decadal Progress:")
    rt_progress = engine.calculate_decadal_progress("Rio Tinto")
    for metric, values in rt_progress.items():
        print(f"  {metric}: {values['percentage_change']:.1f}% change")
    
    print("\nLundin Mining Decadal Progress:")
    lm_progress = engine.calculate_decadal_progress("Lundin Mining")
    for metric, values in lm_progress.items():
        print(f"  {metric}: {values['percentage_change']:.1f}% change")


if __name__ == "__main__":
    main()
