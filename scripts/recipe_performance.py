"""Render same-workload measured configurations without browser chart dependencies."""

from __future__ import annotations

import html
import math


def esc(value: object) -> str:
    return html.escape(str(value), quote=True).replace("{", "&#123;")


def _number(value: object, *, positive: bool = False) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        and (value > 0 if positive else value >= 0)
    )


def _fmt(value: float) -> str:
    return f"{value:,.3g}"


_SCRIPT = " ".join(
    """
(root) => {
const workload = root.querySelector('select[name=performance-suite]');
const panels = Array.from(root.querySelectorAll('[data-performance-suite]'));
const tooltip = root.querySelector('[data-performance-tooltip]');
const points = Array.from(root.querySelectorAll('[data-recipe]'));
let selected = null;
const configuration = root.closest('[data-configuration-root]');
const instruction = tooltip.textContent;
const highlight = (point) => {
for (const other of points) {
other.setAttribute('opacity', !point || other === point ? '1' : '0.35');
other.querySelector('circle').setAttribute('stroke-width', other === point ? '3' : '1.5');
}
tooltip.textContent = point ? point.dataset.details : instruction;
};
const activate = (point) => {
selected = point;
highlight(point);
if (!configuration) { return; }
const instance = configuration.querySelector('select[name=instance]');
const scenario = configuration.querySelector('select[name=scenario]');
if (!instance || !scenario) { return; }
instance.value = point.dataset.instance;
instance.dispatchEvent(new Event('input', { bubbles: true }));
instance.dispatchEvent(new Event('change', { bubbles: true }));
scenario.value = point.dataset.recipe;
scenario.dispatchEvent(new Event('input', { bubbles: true }));
scenario.dispatchEvent(new Event('change', { bubbles: true }));
};
for (const point of points) {
point.addEventListener('mouseenter', () => highlight(point));
point.addEventListener('mouseleave', () => { if (document.activeElement !== point) { highlight(selected); } });
point.addEventListener('focus', () => highlight(point));
point.addEventListener('blur', () => highlight(selected));
point.addEventListener('click', () => activate(point));
point.addEventListener('keydown', (event) => {
if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); activate(point); }
});
}
const syncSelection = () => {
selected = configuration ? points.find(point => point.dataset.recipe === configuration.dataset.recipe && !point.closest('[data-performance-suite]').hidden) || null : null;
highlight(selected);
};
if (configuration) { configuration.addEventListener('configurationchange', syncSelection); }
if (workload) {
workload.addEventListener('change', () => {
for (const panel of panels) { panel.hidden = panel.dataset.performanceSuite !== workload.value; }
syncSelection();
});
}
syncSelection();
return () => {
if (configuration) { configuration.removeEventListener('configurationchange', syncSelection); }
};
}
""".split()
)


def _point(recipe: dict, metric: dict) -> dict | None:
    instance = recipe.get("instance") or {}
    measured = recipe.get("measured") or {}
    price = instance.get("price_per_hour_usd")
    throughput, latency = metric.get("output_throughput"), metric.get("median_ttft_ms")
    if not (
        measured.get("region")
        and measured.get("date")
        and instance.get("type")
        and recipe.get("recipe_name")
        and instance.get("price_region", "us-east-1") == "us-east-1"
        and _number(price, positive=True)
        and _number(throughput)
        and _number(latency)
    ):
        return None
    scenario = (recipe.get("scenario") or {}).get("label") or "Default"
    label = f"{instance['type']} - {scenario}"
    details = (
        f"{label}; "
        f"output throughput: {_fmt(throughput)} tokens/s; median TTFT: {_fmt(latency / 1000)} s; "
        f"instance price: ${price:,.4f}/h (us-east-1); workload: {metric['suite']}; "
        f"nominal input tokens: {_nominal(metric.get('input_tokens'))}; "
        f"nominal output tokens: {_nominal(metric.get('output_tokens'))}; "
        f"concurrency: {_nominal(metric.get('concurrency'))}; "
        f"measured in {measured['region']} on {measured['date']}"
    )
    return {
        "recipe": recipe["recipe_name"], "instance": instance["type"], "label": label,
        "details": details, "x": throughput, "y": latency / 1000, "price": price,
    }


def _nominal(value: object) -> str:
    return str(value) if _number(value) else "not recorded"


def _svg(points: list[dict], suite: str, max_price: float) -> list[str]:
    # Zero-based axes retain honest comparisons and give zero-valued records room.
    xmax = max((point["x"] for point in points), default=0) * 1.15 or 1
    ymax = max((point["y"] for point in points), default=0) * 1.15 or 1
    if not math.isfinite(xmax):
        xmax = max(point["x"] for point in points)
    if not math.isfinite(ymax):
        ymax = max(point["y"] for point in points)
    left, top, width, height = 115, 65, 640, 290
    lines = [
        '<div class="overflow-x-auto">',
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 470" width="840" role="group" '
        f'aria-label="{esc(suite)}: output throughput and median time to first token" '
        'style="width:100%;min-width:640px;height:auto;color:inherit" fill="currentColor">',
        '<text x="115" y="23" font-size="16">Median TTFT (seconds), lower is better (top)</text>',
    ]
    for tick in range(5):
        ratio = tick / 4
        x, y = left + width * ratio, top + height * ratio
        lines += [
            f'<line x1="{x:g}" x2="{x:g}" y1="{top}" y2="{top + height}" stroke="currentColor" stroke-opacity="0.13" />',
            f'<line x1="{left}" x2="{left + width}" y1="{y:g}" y2="{y:g}" stroke="currentColor" stroke-opacity="0.13" />',
            f'<text x="{x:g}" y="385" text-anchor="middle" font-size="14">{_fmt(xmax * ratio)}</text>',
            f'<text x="100" y="{y + 4:g}" text-anchor="end" font-size="14">{_fmt(ymax * ratio)}</text>',
        ]
    lines += [
        f'<path d="M {left} {top} V {top + height} H {left + width}" fill="none" stroke="currentColor" />',
        '<text x="435" y="415" text-anchor="middle" font-size="16">Output throughput (tokens/s), higher is better (right)</text>',
    ]
    for point in points:
        x = left + width * (point["x"] / xmax)
        y = top + height * (point["y"] / ymax)
        radius = 24 * math.sqrt(point["price"] / max_price)
        lines += [
            f'<g tabindex="0" role="button" aria-label="{esc(point["details"])}. Select configuration." '
            f'data-recipe="{esc(point["recipe"])}" data-instance="{esc(point["instance"])}" '
            f'data-details="{esc(point["details"])}" style="cursor:pointer">',
            f'<title>{esc(point["details"])}</title>',
            f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{radius:.6f}" fill="currentColor" fill-opacity="0.22" stroke="currentColor" stroke-width="1.5" />',
            f'<text x="{x:.3f}" y="{y - radius - 8:.3f}" text-anchor="middle" font-size="14" fill="currentColor">{esc(point["label"])}</text>',
            '</g>',
        ]
    lines += ['</svg>', '</div>']
    return lines


def performance_plot(recipes: list[dict]) -> list[str]:
    """Return Markdown-safe HTML lines for already publication-eligible model rows.

    Each point uses X and Y from one metric record. A suite is shared by the whole
    visible chart; configurations without a usable record are explicitly omitted.
    The caller retains responsibility for publication/validation gating.
    """
    suites: dict[str, list[dict]] = {}
    for recipe in recipes:
        for metric in recipe.get("metrics") or []:
            suite = metric.get("suite")
            if not isinstance(suite, str) or not suite:
                continue
            scope = f"{suite} (concurrency: {_nominal(metric.get('concurrency'))})"
            points = suites.setdefault(scope, [])
            point = _point(recipe, metric)
            if point is not None:
                points.append(point)
    if not any(suites.values()):
        return [
            "Performance comparison is unavailable: no measured configuration has both output throughput and median TTFT for the same workload, plus a known positive us-east-1 instance price.",
            "",
        ]
    ordered = sorted(suites, key=lambda scope: (not scope.startswith("concurrency ("), scope))
    max_price = max(point["price"] for points in suites.values() for point in points)
    lines = [
        f'<div data-performance-plot {{@attach {_SCRIPT}}}>',
        "",
        '<label class="font-semibold">Workload <select name="performance-suite" class="rounded-lg border border-gray-200 bg-white px-3 py-2 text-gray-900 dark:border-gray-700 dark:bg-gray-950 dark:text-white">',
        *[f'<option value="{esc(suite)}">{esc(suite)}</option>' for suite in ordered],
        '</select></label>',
        "",
        '<p>Both axes come from one measurement record. The selected scope groups benchmark suite and recorded concurrency, not an exact workload definition. Nominal token lengths can vary and are shown in point details. Bubble area represents hourly instance price in us-east-1. Lower latency is at the top. Click a point, or focus it and press Enter, to select its configuration.</p>',
        "",
    ]
    for index, suite in enumerate(ordered):
        points = suites[suite]
        missing = len(recipes) - len({(point["instance"], point["recipe"]) for point in points})
        lines += [f'<div data-performance-suite="{esc(suite)}"{" hidden" if index else ""}>', ""]
        if points:
            lines += _svg(points, suite, max_price)
        else:
            lines += ['<p>Performance comparison is unavailable for this workload: no configuration has paired finite metrics and a known positive us-east-1 price.</p>']
        if missing > 0:
            lines += [f'<p>{missing} configuration(s) unavailable for this workload: paired measurements or a known positive us-east-1 price are missing.</p>']
        lines += ["", '</div>', ""]
    lines += [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 65" width="600" role="img" aria-label="Bubble area price legend, US dollars per hour in us-east-1" style="width:100%;max-width:600px;height:auto;color:inherit">',
    ]
    for index, fraction in enumerate((0.25, 0.5, 1)):
        x, radius = 30 + index * 195, 24 * math.sqrt(fraction)
        lines += [
            f'<circle cx="{x}" cy="30" r="{radius:.6f}" fill="currentColor" fill-opacity="0.22" stroke="currentColor" />',
            f'<text x="{x + 32}" y="35" fill="currentColor" font-size="12">${max_price * fraction:,.2f}/h</text>',
        ]
    lines += [
        '</svg>', "",
        '<p data-performance-tooltip role="status" aria-live="polite" class="rounded-lg border border-gray-200 p-3 text-sm dark:border-gray-700">Hover or focus a point for its configuration, measurements, nominal token counts, concurrency, region and date.</p>',
        "", '</div>', "",
    ]
    return lines
