def format_report(summary: dict, warnings: list[str]) -> str:
    lines = [
        '=== HOME BUDGET REPORT ===',
        f"Valid records: {summary['valid_count']}",
        f"Total spent: {summary['total_spent']:.2f}",
        f"Average per record: {summary['average_expense']:.2f}",
        '',
        'Totals by category:',
    ]
    for category, amount in summary['by_category'].items():
        lines.append(f'  - {category}: {amount:.2f}')
    if warnings:
        lines.append('')
        lines.append('Warnings (skipped rows):')
        for warning in warnings:
            lines.append(f'  * {warning}')
    return '\n'.join(lines)
