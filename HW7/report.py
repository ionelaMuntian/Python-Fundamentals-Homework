def generate_report(data: dict) -> str:
    passed = {name: score for name, score in data.items() if score >= 80}
    report_lines = ["Student Report\n--------------"]

    for name in sorted(passed):
        report_lines.append(f"{name}: {passed[name]}")

    return "\n".join(report_lines)
