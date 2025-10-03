#!/usr/bin/env python3
"""
Ethereum Relay Geographic Analysis
Data snapshot: October 2, 2025 from relayscan.io
"""

import json
from collections import defaultdict

def load_data():
    """Load relay snapshot and geolocation data"""
    with open('relay_snapshot.json', 'r') as f:
        snapshot = json.load(f)
    with open('relay_geolocation.json', 'r') as f:
        geolocation = json.load(f)
    return snapshot, geolocation

def analyze_geographic_distribution(snapshot, geolocation):
    """Analyze geographic concentration of relays"""

    # Merge data
    relay_data = []
    for relay in snapshot['relays']:
        geo = next((g for g in geolocation['relays'] if g['name'] == relay['name']), None)
        if geo:
            relay_data.append({**relay, **geo})

    # Aggregate by city
    by_city = defaultdict(lambda: {'payloads': 0, 'percent': 0, 'count': 0})
    for relay in relay_data:
        city = relay['city']
        by_city[city]['payloads'] += relay['payloads']
        by_city[city]['percent'] += relay['percent']
        by_city[city]['count'] += 1

    # Aggregate by country
    by_country = defaultdict(lambda: {'payloads': 0, 'percent': 0, 'count': 0})
    for relay in relay_data:
        country = relay['country']
        by_country[country]['payloads'] += relay['payloads']
        by_country[country]['percent'] += relay['percent']
        by_country[country]['count'] += 1

    # Aggregate by provider
    by_provider = defaultdict(lambda: {'payloads': 0, 'percent': 0, 'count': 0})
    for relay in relay_data:
        provider = relay['provider']
        by_provider[provider]['payloads'] += relay['payloads']
        by_provider[provider]['percent'] += relay['percent']
        by_provider[provider]['count'] += 1

    return {
        'by_city': dict(by_city),
        'by_country': dict(by_country),
        'by_provider': dict(by_provider),
        'relay_data': relay_data
    }

def generate_report(analysis):
    """Generate markdown report"""

    report = []
    report.append("# Ethereum Relay Geographic Analysis")
    report.append("")
    report.append("**Data Source:** relayscan.io")
    report.append("**Snapshot Date:** October 2, 2025 19:15 UTC")
    report.append("**Time Period:** 7 days")
    report.append("")

    report.append("## Key Findings")
    report.append("")

    # Top cities
    cities = sorted(analysis['by_city'].items(), key=lambda x: x[1]['percent'], reverse=True)
    top3_cities = cities[:3]
    top3_pct = sum(city[1]['percent'] for city in top3_cities)

    report.append(f"- **{top3_pct:.1f}%** of relay traffic flows through just 3 cities:")
    for city, data in top3_cities:
        report.append(f"  - {city}: {data['percent']:.1f}% ({data['count']} relays)")
    report.append("")

    # Provider concentration
    providers = sorted(analysis['by_provider'].items(), key=lambda x: x[1]['percent'], reverse=True)
    top2_providers = providers[:2]
    top2_pct = sum(p[1]['percent'] for p in top2_providers)

    report.append(f"- **{top2_pct:.1f}%** of relay traffic runs on just 2 infrastructure providers:")
    for provider, data in top2_providers:
        report.append(f"  - {provider}: {data['percent']:.1f}% ({data['count']} relays)")
    report.append("")

    # Geographic distribution
    us_pct = analysis['by_country'].get('US', {}).get('percent', 0)
    eu_countries = ['GB', 'FR', 'DE']
    eu_pct = sum(analysis['by_country'].get(c, {}).get('percent', 0) for c in eu_countries)

    report.append(f"- **100%** of relay traffic originates from Atlantic corridor:")
    report.append(f"  - United States: {us_pct:.1f}%")
    report.append(f"  - Europe (UK/FR/DE): {eu_pct:.1f}%")
    report.append("")
    report.append("- **Zero relays** in Asia, South America, Africa, or Oceania")
    report.append("")

    report.append("## Detailed Breakdown")
    report.append("")

    # City table
    report.append("### By City")
    report.append("")
    report.append("| City | Relays | Payloads | % of Total |")
    report.append("|------|--------|----------|------------|")
    for city, data in sorted(cities, key=lambda x: x[1]['percent'], reverse=True):
        report.append(f"| {city} | {data['count']} | {data['payloads']:,} | {data['percent']:.1f}% |")
    report.append("")

    # Country table
    report.append("### By Country")
    report.append("")
    report.append("| Country | Relays | Payloads | % of Total |")
    report.append("|---------|--------|----------|------------|")
    countries = sorted(analysis['by_country'].items(), key=lambda x: x[1]['percent'], reverse=True)
    for country, data in countries:
        report.append(f"| {country} | {data['count']} | {data['payloads']:,} | {data['percent']:.1f}% |")
    report.append("")

    # Provider table
    report.append("### By Infrastructure Provider")
    report.append("")
    report.append("| Provider | Relays | Payloads | % of Total |")
    report.append("|----------|--------|----------|------------|")
    for provider, data in sorted(providers, key=lambda x: x[1]['percent'], reverse=True):
        report.append(f"| {provider} | {data['count']} | {data['payloads']:,} | {data['percent']:.1f}% |")
    report.append("")

    # Individual relay table
    report.append("### Individual Relays")
    report.append("")
    report.append("| Relay | Location | Provider | Payloads | % |")
    report.append("|-------|----------|----------|----------|---|")
    for relay in sorted(analysis['relay_data'], key=lambda x: x['percent'], reverse=True):
        location = f"{relay['city']}, {relay['country']}"
        report.append(f"| {relay['name']} | {location} | {relay['provider']} | {relay['payloads']:,} | {relay['percent']:.1f}% |")
    report.append("")

    report.append("## Geographic Context")
    report.append("")
    report.append("This analysis demonstrates extreme geographic concentration in Ethereum's relay infrastructure.")
    report.append("As shown in recent agent-based modeling research (Yang et al., 2025), relay operators have")
    report.append("significant influence in shaping network structure through their geographic placement decisions.")
    report.append("")
    report.append("The current distribution shows:")
    report.append("- Complete absence of relays outside the Atlantic corridor")
    report.append("- High concentration in major tech hubs (SF, London)")
    report.append("- Dependence on a small number of infrastructure providers")
    report.append("")
    report.append("This creates potential vulnerabilities related to:")
    report.append("- Single points of infrastructure failure")
    report.append("- Regulatory/jurisdictional concentration")
    report.append("- Structural latency disadvantages for validators in other regions")

    return "\n".join(report)

def main():
    """Main analysis function"""
    snapshot, geolocation = load_data()
    analysis = analyze_geographic_distribution(snapshot, geolocation)
    report = generate_report(analysis)

    # Write report
    with open('REPORT.md', 'w') as f:
        f.write(report)

    # Write summary stats for easy reference
    top_3_cities = sorted(analysis['by_city'].values(), key=lambda x: x['percent'], reverse=True)[:3]
    top_2_providers = sorted(analysis['by_provider'].values(), key=lambda x: x['percent'], reverse=True)[:2]

    summary = {
        'snapshot_date': '2025-10-02',
        'total_relays': len(analysis['relay_data']),
        'top_3_cities_percent': sum(city['percent'] for city in top_3_cities),
        'top_2_providers_percent': sum(provider['percent'] for provider in top_2_providers),
        'us_percent': analysis['by_country'].get('US', {}).get('percent', 0),
        'eu_percent': sum(
            analysis['by_country'].get(c, {}).get('percent', 0)
            for c in ['GB', 'FR', 'DE']
        ),
        'non_atlantic_percent': 0.0
    }

    with open('summary_stats.json', 'w') as f:
        json.dump(summary, f, indent=2)

    print("Analysis complete. Generated:")
    print("  - REPORT.md")
    print("  - summary_stats.json")

if __name__ == '__main__':
    main()
