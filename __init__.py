# MSCI281 Supply Chain Sustainability Analysis
# Comparative study of Rio Tinto and Lundin Mining environmental performance

"""
Supply Chain Sustainability Analysis Module

This package provides analytical tools for comparing sustainability performance
across mining companies using GRI framework analysis, Resource-Based View,
and Triple Bottom Line assessment methodologies.

Modules:
    - data_collection_framework: Aggregation and normalisation of sustainability metrics
    - gri_metrics_processor: GRI category analysis and benchmarking
    - theoretical_framework_integration: RBV, TBL, and SCRM analytical tools
    - visualisation_generator: Publication-quality comparative visualisations

Example usage:
    from src.gri_metrics_processor import GRIAnalysisEngine, EmissionsProfile
    
    engine = GRIAnalysisEngine()
    engine.register_company("Rio Tinto", 37, 54.0, 330)
    engine.add_emissions_data("Rio Tinto", 2023, 
                              EmissionsProfile(28.0, 9.0), 
                              "Annual Report")
"""

__version__ = "1.0.0"
__author__ = "MSCI281 Coursework"

from .gri_metrics_processor import (
    GRICategory,
    GRIMetric,
    EmissionsProfile,
    ResourceManagementProfile,
    BiodiversityProfile,
    SupplierEngagementProfile,
    CommunityImpactProfile,
    GRIAnalysisEngine
)

from .visualisation_generator import (
    CompanyMetrics,
    SustainabilityVisualiser
)

__all__ = [
    "GRICategory",
    "GRIMetric", 
    "EmissionsProfile",
    "ResourceManagementProfile",
    "BiodiversityProfile",
    "SupplierEngagementProfile",
    "CommunityImpactProfile",
    "GRIAnalysisEngine",
    "CompanyMetrics",
    "SustainabilityVisualiser"
]
