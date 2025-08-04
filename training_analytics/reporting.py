from __future__ import annotations

from pathlib import Path
from typing import Dict, Mapping

from jinja2 import Environment, FileSystemLoader, select_autoescape


def _get_env(template_dir: Path) -> Environment:
    return Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(["html", "xml"]),
    )


def generate_html_report(
    metrics: Mapping[str, Dict[str, float]], output_path: str | Path
) -> Path:
    """Render *metrics* into an HTML file at *output_path*.

    Parameters
    ----------
    metrics: Mapping[str, Dict[str, float]]
        Dictionary structured like: {
            "performance": {...},
            "engagement": {...},
            "roi": {...}
        }
    output_path: str | pathlib.Path
        Where to write the HTML file.
    """
    template_dir = Path(__file__).with_suffix("").parent / "templates"
    template_dir.mkdir(exist_ok=True)

    template_file = template_dir / "report.html.jinja"
    if not template_file.exists():
        # Create a minimal default template on first run
        template_file.write_text(
            """<!doctype html>
<html lang=\"en\">
<head>
    <meta charset=\"utf-8\">
    <title>Training Effectiveness Report</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 2rem; }
        h1 { color: #333; }
        table { border-collapse: collapse; width: 60%; margin-bottom: 2rem; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
    </style>
</head>
<body>
    <h1>Training Effectiveness Report</h1>

    {% for section, data in metrics.items() %}
    <h2>{{ section.capitalize() }} Metrics</h2>
    <table>
        <tbody>
        {% for key, value in data.items() %}
            <tr>
                <th>{{ key.replace('_', ' ').capitalize() }}</th>
                <td>{{ value }}{% if 'rate' in key or 'percentage' in key or key == 'roi' %}%{% endif %}</td>
            </tr>
        {% endfor %}
        </tbody>
    </table>
    {% endfor %}
</body>
</html>
""",
            encoding="utf-8",
        )

    env = _get_env(template_dir)
    template = env.get_template("report.html.jinja")

    rendered = template.render(metrics=metrics)
    dest = Path(output_path).expanduser().resolve()
    dest.write_text(rendered, encoding="utf-8")
    return dest