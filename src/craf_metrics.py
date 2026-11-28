"""
CRAF'd Ecosystem Analysis - Key Metrics Script
===============================================

This script provides quick access to key metrics and can be used to generate
ad-hoc analysis or verify specific findings from the main notebook.

Usage:
    python craf_metrics.py [--metric finding1|finding2|finding3|all]
    
Example:
    python craf_metrics.py --metric finding1
    python craf_metrics.py --metric all
"""

import pandas as pd
import numpy as np
from pathlib import Path
import argparse

# Configuration
DATA_DIR = Path('../data')

def load_data():
    """Load all CSV files into a dictionary."""
    datasets = {}
    csv_files = [
        'countries', 'donors', 'agencies', 'organizations', 'organization_types',
        'projects', 'themes', 'types',
        'agency_project_funding', 'agency_organization_funding', 
        'organization_project', 'project_themes'
    ]
    
    for file in csv_files:
        filepath = DATA_DIR / f'{file}.csv'
        datasets[file] = pd.read_csv(filepath)
    
    return datasets

def calculate_concentration_metrics(datasets):
    """Calculate Finding 1: Funding Concentration."""
    print("\n" + "="*70)
    print("FINDING 1: HIGH FUNDING CONCENTRATION")
    print("="*70)
    
    agencies = datasets['agencies']
    donors = datasets['donors']
    donor_map = dict(zip(donors['id'], donors['name']))
    
    donor_agency = agencies.groupby('donor_id').size().reset_index(name='num_agencies')
    donor_agency['donor_name'] = donor_agency['donor_id'].map(donor_map)
    donor_agency = donor_agency.sort_values('num_agencies', ascending=False)
    
    # Calculate HHI
    donor_shares = (donor_agency['num_agencies'] / donor_agency['num_agencies'].sum()) * 100
    hhi = (donor_shares ** 2).sum()
    
    # Top donor share
    top_donor_share = (donor_agency['num_agencies'].iloc[0] / donor_agency['num_agencies'].sum()) * 100
    top_5_share = (donor_agency['num_agencies'].head(5).sum() / donor_agency['num_agencies'].sum()) * 100
    
    # Pareto analysis
    cumsum_pct = (donor_agency['num_agencies'].sort_values(ascending=False).cumsum() / 
                  donor_agency['num_agencies'].sum() * 100)
    donors_for_80pct = (cumsum_pct >= 80).idxmax() + 1
    
    print(f"\nConcentration Index (HHI): {hhi:.0f}")
    print(f"  → Interpretation: {'HIGHLY CONCENTRATED' if hhi > 2500 else 'MODERATE' if hhi > 1500 else 'COMPETITIVE'}")
    
    print(f"\nTop Donor Market Share: {top_donor_share:.1f}%")
    print(f"  → Donor: {donor_agency.iloc[0]['donor_name']}")
    print(f"  → Agencies: {int(donor_agency.iloc[0]['num_agencies'])}")
    
    print(f"\nTop 5 Donors: {top_5_share:.1f}% of all agency relationships")
    
    print(f"\n80-20 Rule (Pareto):")
    print(f"  → Top {donors_for_80pct} donors ({donors_for_80pct/len(donor_agency)*100:.1f}%) fund 80% of agencies")
    
    print(f"\nTop 10 Donors:")
    for idx, row in donor_agency.head(10).iterrows():
        pct = (row['num_agencies'] / donor_agency['num_agencies'].sum()) * 100
        print(f"  {row['donor_name']}: {int(row['num_agencies'])} agencies ({pct:.1f}%)")
    
    return {'hhi': hhi, 'top_donor_share': top_donor_share, 'pareto_80': donors_for_80pct}

def calculate_collaboration_metrics(datasets):
    """Calculate Finding 2: Limited Cross-Organization Collaboration."""
    print("\n" + "="*70)
    print("FINDING 2: LIMITED CROSS-ORGANIZATION COLLABORATION")
    print("="*70)
    
    org_project = datasets['organization_project']
    cross_org_projects = org_project.groupby('project_id').size()
    
    single_org = (cross_org_projects == 1).sum()
    multi_org = (cross_org_projects >= 2).sum()
    single_pct = single_org / len(cross_org_projects) * 100
    multi_pct = multi_org / len(cross_org_projects) * 100
    
    print(f"\nProject Collaboration Patterns:")
    print(f"  → Single-org projects: {single_org} ({single_pct:.1f}%)")
    print(f"  → Multi-org projects: {multi_org} ({multi_pct:.1f}%)")
    print(f"  → Average orgs per project: {cross_org_projects.mean():.2f}")
    
    # Organization connections
    org_pairs = org_project.merge(org_project, on='project_id')
    org_pairs = org_pairs[org_pairs['organization_id_x'] != org_pairs['organization_id_y']]
    org_connections = org_pairs.groupby('organization_id_x')['organization_id_y'].nunique()
    
    isolated = (org_connections == 0).sum()
    isolated_total = len(datasets['organizations'])
    
    print(f"\nOrganization Connectivity:")
    print(f"  → Isolated (no collaborations): {isolated}/{isolated_total} ({isolated/isolated_total*100:.1f}%)")
    print(f"  → Average collaborators per org: {org_connections.mean():.1f}")
    print(f"  → Max collaborators: {org_connections.max():.0f}")
    
    return {'single_org_pct': single_pct, 'multi_org_pct': multi_pct, 'avg_collab': org_connections.mean()}

def calculate_geographic_thematic_metrics(datasets):
    """Calculate Finding 3: Geographic and Thematic Concentration."""
    print("\n" + "="*70)
    print("FINDING 3: GEOGRAPHIC & THEMATIC CONCENTRATION")
    print("="*70)
    
    organizations = datasets['organizations']
    countries = datasets['countries']
    country_map = dict(zip(countries['id'], countries['name']))
    
    organizations['country_name'] = organizations['country_id'].map(country_map)
    
    # Geographic concentration
    org_by_country = organizations.groupby('country_name').size().reset_index(name='num_orgs')
    org_by_country = org_by_country.sort_values('num_orgs', ascending=False)
    
    top_5 = org_by_country[org_by_country['country_name'].notna()].head(5)['num_orgs'].sum()
    top_5_pct = top_5 / len(organizations) * 100
    
    print(f"\nGeographic Concentration:")
    print(f"  → Total organizations: {len(organizations)}")
    print(f"  → Top 5 countries: {int(top_5)} organizations ({top_5_pct:.1f}%)")
    print(f"\n  Top 10 Countries:")
    for idx, row in org_by_country[org_by_country['country_name'].notna()].head(10).iterrows():
        pct = row['num_orgs'] / len(organizations) * 100
        print(f"    {row['country_name']}: {int(row['num_orgs'])} ({pct:.1f}%)")
    
    # Thematic concentration
    project_themes = datasets['project_themes']
    themes = datasets['themes'].merge(
        datasets['types'],
        left_on='type_id',
        right_on='id',
        suffixes=('_theme', '_type')
    )
    
    project_themes_enriched = project_themes.merge(
        themes[['id', 'name_theme', 'name_type']],
        left_on='theme_id',
        right_on='id'
    )
    
    theme_coverage = project_themes_enriched.groupby('name_type')['project_id'].nunique()
    
    print(f"\nThematic Distribution:")
    print(f"  → Total projects: {len(datasets['projects'])}")
    print(f"  → Theme categories: {len(theme_coverage)}")
    print(f"\n  Projects by Theme Category:")
    for theme_type, count in theme_coverage.sort_values(ascending=False).items():
        pct = count / len(datasets['projects']) * 100
        print(f"    {theme_type}: {int(count)} ({pct:.1f}%)")
    
    # Organization types
    org_types = organizations['organization_type_id'].map(
        dict(zip(datasets['organization_types']['id'], datasets['organization_types']['name']))
    )
    
    print(f"\nOrganization Type Distribution:")
    for org_type, count in org_types.value_counts().items():
        pct = count / len(organizations) * 100
        print(f"  {org_type}: {int(count)} ({pct:.1f}%)")
    
    return {'top_5_pct': top_5_pct, 'num_themes': len(theme_coverage)}

def print_summary(datasets):
    """Print ecosystem summary statistics."""
    print("\n" + "="*70)
    print("ECOSYSTEM SUMMARY")
    print("="*70)
    
    print(f"\nEntities:")
    print(f"  Organizations: {len(datasets['organizations'])}")
    print(f"  Projects: {len(datasets['projects'])}")
    print(f"  Donors: {len(datasets['donors'])}")
    print(f"  Agencies: {len(datasets['agencies'])}")
    print(f"  Themes: {len(datasets['themes'])}")
    
    print(f"\nRelationships:")
    print(f"  Agency → Project: {len(datasets['agency_project_funding'])}")
    print(f"  Agency → Organization: {len(datasets['agency_organization_funding'])}")
    print(f"  Organization → Project: {len(datasets['organization_project'])}")
    print(f"  Project → Theme: {len(datasets['project_themes'])}")
    
    # Budget data quality
    orgs = datasets['organizations']
    has_budget = (orgs['estimated_budget'].notna() | orgs['programme_budget'].notna()).sum()
    print(f"\nData Quality:")
    print(f"  Organizations with budget info: {has_budget}/{len(orgs)} ({has_budget/len(orgs)*100:.1f}%)")

def main():
    parser = argparse.ArgumentParser(description='CRAF\'d Ecosystem Analysis Metrics')
    parser.add_argument('--metric', 
                       choices=['summary', 'finding1', 'finding2', 'finding3', 'all'],
                       default='all',
                       help='Which metric to calculate')
    
    args = parser.parse_args()
    
    print("\n" + "█"*70)
    print("CRAF'D ECOSYSTEM ANALYSIS - KEY METRICS")
    print("█"*70)
    
    # Load data
    datasets = load_data()
    print(f"\n✓ Data loaded ({len(datasets)} tables)")
    
    # Calculate metrics based on argument
    if args.metric in ['summary', 'all']:
        print_summary(datasets)
    
    if args.metric in ['finding1', 'all']:
        calculate_concentration_metrics(datasets)
    
    if args.metric in ['finding2', 'all']:
        calculate_collaboration_metrics(datasets)
    
    if args.metric in ['finding3', 'all']:
        calculate_geographic_thematic_metrics(datasets)
    
    print("\n" + "█"*70)
    print("Analysis complete. See main notebook for visualizations and details.")
    print("█"*70 + "\n")

if __name__ == '__main__':
    main()
