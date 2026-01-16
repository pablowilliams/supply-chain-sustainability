# visualisation_generator.py
# Comparative sustainability visualisation module for mining industry analysis

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass

# Configure plotting style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

@dataclass
class CompanyMetrics:
    """Container for company sustainability metrics."""
    name: str
    colour: str
    emissions_2013: float
    emissions_2023: float
    renewable_2013: float
    renewable_2023: float
    waste_diversion_2013: float
    waste_diversion_2023: float
    water_recycled_2013: float
    water_recycled_2023: float


class SustainabilityVisualiser:
    """
    Generate publication-quality visualisations for comparative sustainability analysis.
    Supports emissions trajectories, resource management comparisons, and benchmark plots.
    """
    
    def __init__(self, output_dir: str = "./outputs/figures"):
        self.output_dir = output_dir
        self.companies: List[CompanyMetrics] = []
        self.fig_dpi = 300
        self.fig_format = "png"
    
    def add_company(self, metrics: CompanyMetrics) -> None:
        """Register company metrics for visualisation."""
        self.companies.append(metrics)
    
    def plot_emissions_trajectory(
        self,
        save: bool = True,
        filename: str = "emissions_trajectory"
    ) -> plt.Figure:
        """
        Generate comparative emissions trajectory plot.
        Shows Scope 1+2 emissions reduction from 2013 to 2023.
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        years = [2013, 2023]
        bar_width = 0.35
        x = np.arange(len(years))
        
        for i, company in enumerate(self.companies):
            emissions = [company.emissions_2013, company.emissions_2023]
            offset = bar_width * (i - len(self.companies) / 2 + 0.5)
            bars = ax.bar(
                x + offset, 
                emissions, 
                bar_width, 
                label=company.name,
                color=company.colour,
                alpha=0.8
            )
            
            # Add reduction annotation
            reduction = ((company.emissions_2013 - company.emissions_2023) / 
                        company.emissions_2013 * 100)
            ax.annotate(
                f'-{reduction:.1f}%',
                xy=(1 + offset, company.emissions_2023),
                xytext=(0, 10),
                textcoords='offset points',
                ha='center',
                fontsize=10,
                fontweight='bold'
            )
        
        ax.set_xlabel('Year', fontsize=12)
        ax.set_ylabel('GHG Emissions (Mt CO₂e)', fontsize=12)
        ax.set_title('Decadal Emissions Reduction Comparison', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(years)
        ax.legend(loc='upper right')
        ax.set_ylim(0, max(c.emissions_2013 for c in self.companies) * 1.2)
        
        plt.tight_layout()
        
        if save:
            fig.savefig(
                f"{self.output_dir}/{filename}.{self.fig_format}",
                dpi=self.fig_dpi,
                bbox_inches='tight'
            )
        
        return fig
    
    def plot_renewable_energy_progression(
        self,
        save: bool = True,
        filename: str = "renewable_progression"
    ) -> plt.Figure:
        """
        Generate renewable energy adoption comparison chart.
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        categories = ['2013', '2023']
        x = np.arange(len(categories))
        bar_width = 0.35
        
        for i, company in enumerate(self.companies):
            renewables = [company.renewable_2013, company.renewable_2023]
            offset = bar_width * (i - len(self.companies) / 2 + 0.5)
            
            bars = ax.bar(
                x + offset,
                renewables,
                bar_width,
                label=company.name,
                color=company.colour,
                alpha=0.8
            )
            
            # Add percentage labels on bars
            for bar, val in zip(bars, renewables):
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 1,
                    f'{val}%',
                    ha='center',
                    fontsize=10
                )
        
        ax.set_xlabel('Year', fontsize=12)
        ax.set_ylabel('Renewable Energy Share (%)', fontsize=12)
        ax.set_title('Renewable Energy Adoption Trajectory', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(categories)
        ax.legend(loc='upper left')
        ax.set_ylim(0, 60)
        
        plt.tight_layout()
        
        if save:
            fig.savefig(
                f"{self.output_dir}/{filename}.{self.fig_format}",
                dpi=self.fig_dpi,
                bbox_inches='tight'
            )
        
        return fig
    
    def plot_resource_management_radar(
        self,
        save: bool = True,
        filename: str = "resource_radar"
    ) -> plt.Figure:
        """
        Generate radar chart comparing resource management dimensions.
        """
        categories = [
            'Waste\nDiversion',
            'Water\nRecycling',
            'Renewable\nEnergy',
            'Emissions\nReduction',
            'Supplier\nCompliance'
        ]
        
        num_vars = len(categories)
        angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
        angles += angles[:1]  # Complete the circle
        
        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
        
        # Sample normalised scores (0-100 scale)
        company_scores = {
            'Rio Tinto': [40, 70, 40, 25, 90],
            'Lundin Mining': [20, 30, 30, 15, 85]
        }
        
        colours = {'Rio Tinto': '#E74C3C', 'Lundin Mining': '#3498DB'}
        
        for company, scores in company_scores.items():
            values = scores + scores[:1]
            ax.plot(angles, values, 'o-', linewidth=2, label=company, color=colours[company])
            ax.fill(angles, values, alpha=0.25, color=colours[company])
        
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories, fontsize=10)
        ax.set_ylim(0, 100)
        ax.set_title('Resource Management Performance Comparison', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
        
        plt.tight_layout()
        
        if save:
            fig.savefig(
                f"{self.output_dir}/{filename}.{self.fig_format}",
                dpi=self.fig_dpi,
                bbox_inches='tight'
            )
        
        return fig
    
    def plot_tbl_comparison(
        self,
        save: bool = True,
        filename: str = "tbl_comparison"
    ) -> plt.Figure:
        """
        Generate Triple Bottom Line comparison visualisation.
        """
        fig, axes = plt.subplots(1, 3, figsize=(14, 5))
        
        companies = ['Rio Tinto', 'Lundin Mining']
        colours = ['#E74C3C', '#3498DB']
        
        # Profit dimension
        profit_metrics = ['Revenue ($B)', 'Operating Cash ($B)', 'Profit After Tax ($B)']
        rio_profit = [54.0, 15.2, 10.1]
        lundin_profit = [2.9, 1.5, 0.8]
        
        x = np.arange(len(profit_metrics))
        width = 0.35
        
        axes[0].bar(x - width/2, rio_profit, width, label='Rio Tinto', color=colours[0])
        axes[0].bar(x + width/2, lundin_profit, width, label='Lundin Mining', color=colours[1])
        axes[0].set_ylabel('USD Billions')
        axes[0].set_title('PROFIT', fontweight='bold')
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(profit_metrics, rotation=45, ha='right')
        axes[0].legend()
        
        # People dimension
        people_metrics = ['Community\nInvestment ($M)', 'Training\nParticipants (k)', 'Healthcare\nProjects']
        rio_people = [1000, 10, 40]
        lundin_people = [50, 5, 15]
        
        x = np.arange(len(people_metrics))
        axes[1].bar(x - width/2, rio_people, width, label='Rio Tinto', color=colours[0])
        axes[1].bar(x + width/2, lundin_people, width, label='Lundin Mining', color=colours[1])
        axes[1].set_title('PEOPLE', fontweight='bold')
        axes[1].set_xticks(x)
        axes[1].set_xticklabels(people_metrics)
        
        # Planet dimension
        planet_metrics = ['GHG Reduction (%)', 'Renewable\nEnergy (%)', 'Waste\nDiversion (%)']
        rio_planet = [25, 40, 40]
        lundin_planet = [15, 30, 20]
        
        x = np.arange(len(planet_metrics))
        axes[2].bar(x - width/2, rio_planet, width, label='Rio Tinto', color=colours[0])
        axes[2].bar(x + width/2, lundin_planet, width, label='Lundin Mining', color=colours[1])
        axes[2].set_title('PLANET', fontweight='bold')
        axes[2].set_xticks(x)
        axes[2].set_xticklabels(planet_metrics)
        
        fig.suptitle('Triple Bottom Line Comparative Assessment', 
                    fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if save:
            fig.savefig(
                f"{self.output_dir}/{filename}.{self.fig_format}",
                dpi=self.fig_dpi,
                bbox_inches='tight'
            )
        
        return fig
    
    def generate_summary_table(self) -> pd.DataFrame:
        """
        Generate summary comparison table for all companies.
        """
        data = []
        
        for company in self.companies:
            emissions_reduction = ((company.emissions_2013 - company.emissions_2023) / 
                                  company.emissions_2013 * 100)
            renewable_increase = company.renewable_2023 - company.renewable_2013
            waste_improvement = company.waste_diversion_2023 - company.waste_diversion_2013
            water_increase = ((company.water_recycled_2023 - company.water_recycled_2013) /
                             company.water_recycled_2013 * 100)
            
            data.append({
                'Company': company.name,
                'Emissions 2013 (Mt CO2e)': company.emissions_2013,
                'Emissions 2023 (Mt CO2e)': company.emissions_2023,
                'Emissions Reduction (%)': round(emissions_reduction, 1),
                'Renewable 2013 (%)': company.renewable_2013,
                'Renewable 2023 (%)': company.renewable_2023,
                'Renewable Increase (pp)': renewable_increase,
                'Waste Diversion 2013 (%)': company.waste_diversion_2013,
                'Waste Diversion 2023 (%)': company.waste_diversion_2023,
                'Waste Improvement (pp)': waste_improvement,
                'Water Recycled 2013 (B litres)': company.water_recycled_2013,
                'Water Recycled 2023 (B litres)': company.water_recycled_2023,
                'Water Increase (%)': round(water_increase, 1)
            })
        
        return pd.DataFrame(data)


def main():
    """Demonstrate visualisation capabilities."""
    
    visualiser = SustainabilityVisualiser(output_dir=".")
    
    # Add company data
    visualiser.add_company(CompanyMetrics(
        name="Rio Tinto",
        colour="#E74C3C",
        emissions_2013=47.0,
        emissions_2023=37.0,
        renewable_2013=15,
        renewable_2023=40,
        waste_diversion_2013=15,
        waste_diversion_2023=40,
        water_recycled_2013=4.0,
        water_recycled_2023=7.0
    ))
    
    visualiser.add_company(CompanyMetrics(
        name="Lundin Mining",
        colour="#3498DB",
        emissions_2013=13.2,
        emissions_2023=11.1,
        renewable_2013=10,
        renewable_2023=30,
        waste_diversion_2013=8,
        waste_diversion_2023=20,
        water_recycled_2013=1.8,
        water_recycled_2023=3.0
    ))
    
    # Generate summary table
    summary = visualiser.generate_summary_table()
    print("Summary Comparison Table:")
    print(summary.to_string(index=False))
    
    print("\nVisualisation module ready for figure generation.")
    print("Call plot methods with save=True to export figures.")


if __name__ == "__main__":
    main()
