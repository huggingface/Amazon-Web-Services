"""Render measured configuration comparisons without browser chart dependencies."""

from __future__ import annotations

import html
import math


_THEME = (
    "--fg:light-dark(var(--color-gray-900),var(--color-gray-100));"
    "--muted:light-dark(var(--color-gray-600),var(--color-gray-400));"
    "--border:light-dark(var(--color-gray-200),var(--color-gray-700));"
    "--surface:light-dark(var(--color-white,white),var(--color-gray-900));"
    "--plot:light-dark(var(--color-gray-50),color-mix(in srgb,var(--color-gray-800) 35%,var(--color-gray-900)));"
    "--raised:light-dark(var(--color-white,white),var(--color-gray-900));"
    "--c1:light-dark(var(--color-blue-600),var(--color-blue-400));"
    "--c2:light-dark(var(--color-violet-600),var(--color-violet-400));"
    "--c3:light-dark(var(--color-orange-600),var(--color-orange-400));"
    "--c4:light-dark(var(--color-emerald-600),var(--color-emerald-400));"
    "--c5:light-dark(var(--color-pink-600),var(--color-pink-400));"
    "--c6:light-dark(var(--color-cyan-600),var(--color-cyan-400));"
    "--action:var(--color-blue-600);--action-ink:var(--color-white,white);"
    "font-family:inherit;font-size:14px;line-height:1.5;color:var(--fg);"
    "background:transparent;margin:24px 0;"
)
_WORKLOADS = {
    "concurrency": "Concurrent requests", "single-request": "Single request",
    "long-decode": "Long answers", "long-prefill": "Long prompts",
    "prefix": "Shared prompt prefix", "sharegpt": "Conversations",
}
_CONCURRENCY_SUITES = {"use-case", "concurrency", "single-request"}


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
    if value == 0:
        return "0"
    if abs(value) >= 100:
        return f"{value:,.0f}"
    return f"{value:.3g}"


def _limit(value: float) -> float:
    if value <= 0:
        return 1
    scale = 10 ** math.floor(math.log10(value))
    for step in (1, 2, 2.5, 5, 10):
        bound = step * scale
        if math.isfinite(bound) and bound > value:
            return bound
    return value


_SCRIPT = " ".join(
    """
(root) => {
const workload = root.querySelector('select[name=performance-suite]');
const panels = Array.from(root.querySelectorAll('[data-performance-suite]'));
const points = Array.from(root.querySelectorAll('g[data-recipe]'));
const configuration = root.closest('[data-configuration-root]');
const inspector = root.querySelector('[data-inspector]');
const applyButton = root.querySelector('[data-use-configuration]');
const count = root.querySelector('[data-point-count]');
const instanceFilter = root.querySelector('select[name=compare-instance]');
const scenarioFilter = root.querySelector('select[name=compare-scenario]');
const reset = root.querySelector('[data-reset-comparison]');
const tableRows = Array.from(root.querySelectorAll('[data-configuration-row]'));
const updateRows = () => {
for (const row of tableRows) {
row.hidden = row.dataset.suite !== workload.value || !matches(row);
}
};
let pinned = null;
const matches = point => (!instanceFilter.value || point.dataset.instance === instanceFilter.value)
&& (!scenarioFilter.value || point.dataset.scenario === scenarioFilter.value);
const refill = (select, values, placeholder, previous = select.value) => {
select.replaceChildren(new Option(placeholder, ''), ...values.map(value => new Option(value, value)));
select.value = values.includes(previous) ? previous : '';
};
const updateFilters = (target = null) => {
const requestedScenario = target ? target.dataset.scenario : scenarioFilter.value;
refill(instanceFilter, [...new Set(points.filter(point => !requestedScenario || point.dataset.scenario === requestedScenario)
.map(point => point.dataset.instance))], 'All instances', target ? target.dataset.instance : instanceFilter.value);
refill(scenarioFilter, [...new Set(points.filter(point => !instanceFilter.value || point.dataset.instance === instanceFilter.value)
.map(point => point.dataset.scenario))], 'All use cases', requestedScenario);
const previous = workload.value;
const options = panels.map(panel => {
const matching = Array.from(panel.querySelectorAll('g[data-recipe]')).filter(matches);
return {panel, count: new Set(matching.map(point => point.dataset.recipe)).size};
}).filter(item => item.count);
workload.replaceChildren(...options.map(item => new Option(item.panel.dataset.workloadLabel + ' (' + item.count + ' configuration' + (item.count === 1 ? '' : 's') + ')', item.panel.dataset.performanceSuite)));
workload.value = options.some(item => item.panel.dataset.performanceSuite === previous) ? previous
: options.reduce((best, item) => !best || item.count > best.count ? item : best, null)?.panel.dataset.performanceSuite || '';
for (const panel of panels) { panel.hidden = panel.dataset.performanceSuite !== workload.value; }
updateRows();
reset.disabled = !instanceFilter.value && !scenarioFilter.value;
pinned = null;
preview = null;
};
let preview = null;
let localSelection = null;
const selectedRecipe = () => configuration ? configuration.dataset.recipe : localSelection;
const visiblePoints = () => points.filter(point => !point.closest('[data-performance-suite]').hidden);
const layout = () => {
const wide = root.clientWidth >= 640;
root.querySelector('[data-chart-workspace]').style.gridTemplateColumns = wide ? 'minmax(0,1fr) 180px' : 'minmax(0,1fr)';
root.querySelector('[data-chart-legend]').style.display = wide ? 'grid' : 'flex';
for (const svg of root.querySelectorAll('[data-performance-chart]')) {
const width = Math.max(280, svg.parentElement.clientWidth || 680);
const left = 58, right = width - 24, top = 45, bottom = 300;
svg.setAttribute('viewBox', '0 0 ' + width + ' 360');
for (const tick of svg.querySelectorAll('[data-x-tick]')) {
const x = left + Number(tick.dataset.xTick) * (right - left);
tick.querySelector('line').setAttribute('x1', x);
tick.querySelector('line').setAttribute('x2', x);
tick.querySelector('text').setAttribute('x', x);
tick.querySelector('line').setAttribute('y1', top);
tick.querySelector('line').setAttribute('y2', bottom);
tick.querySelector('text').setAttribute('y', bottom + 20);
}
for (const tick of svg.querySelectorAll('[data-y-tick]')) {
const y = top + Number(tick.dataset.yTick) * (bottom - top);
tick.querySelector('line').setAttribute('y1', y);
tick.querySelector('line').setAttribute('y2', y);
tick.querySelector('text').setAttribute('y', y + 4);
tick.querySelector('line').setAttribute('x2', right);
}
svg.querySelector('[data-axis]').setAttribute('d', 'M ' + left + ' ' + top + ' V ' + bottom + ' H ' + right);
svg.querySelector('[data-x-label]').setAttribute('x', (left + right) / 2);
svg.querySelector('[data-x-label]').setAttribute('y', '345');
svg.querySelector('[data-x-label]').textContent = 'Output throughput (tokens/s)';
for (const point of svg.querySelectorAll('g[data-recipe]')) {
const x = left + Number(point.dataset.x) / Number(svg.dataset.xmax) * (right - left);
const y = top + Number(point.dataset.y) / Number(svg.dataset.ymax) * (bottom - top);
point.dataset.cx = x;
point.dataset.cy = y;
for (const circle of point.querySelectorAll('circle')) {
circle.setAttribute('cx', x);
circle.setAttribute('cy', y);
}
const label = point.querySelector('[data-point-label]');
label.setAttribute('x', x > width / 2 ? Math.min(right, x + 12) : Math.max(left, x - 12));
label.setAttribute('text-anchor', x > width / 2 ? 'end' : 'start');
label.setAttribute('y', y - Number(point.dataset.radius) - 10);
label.setAttribute('font-size', width < 440 ? '12' : '13');
}
}
};
const render = () => {
const available = visiblePoints();
const highlighted = available.filter(matches);
const active = [preview, pinned].find(point => point && available.includes(point)) || (highlighted.length === 1 ? highlighted[0] : null);
const total = new Set(points.filter(matches).map(point => point.dataset.recipe)).size;
count.textContent = highlighted.length + ' of ' + available.length + ' configurations highlighted.'
+ (total > highlighted.length ? ' ' + (total - highlighted.length) + ' matching configurations have no measurement at this load.' : '');
for (const point of points) {
const focused = point === active;
const matching = matches(point);
point.setAttribute('opacity', matching || focused ? '1' : '0.35');
const bubble = point.querySelector('[data-bubble]');
bubble.setAttribute('fill', matching || focused ? point.dataset.color : 'var(--muted)');
bubble.setAttribute('stroke', matching || focused ? point.dataset.color : 'var(--muted)');
bubble.setAttribute('fill-opacity', focused ? '0.87' : matching && (instanceFilter.value || scenarioFilter.value) ? '0.62' : '0.29');
point.querySelector('[data-ring]').setAttribute('opacity', focused ? '1' : '0');
point.querySelector('[data-point-label]').setAttribute('opacity', focused ? '1' : '0');
point.setAttribute('aria-pressed', point === pinned ? 'true' : 'false');
}
for (const panel of panels) {
const crosshair = panel.querySelector('[data-crosshair]');
if (!crosshair) { continue; }
const visible = active && !panel.hidden && panel.contains(active);
crosshair.setAttribute('opacity', visible ? '1' : '0');
const tooltip = panel.querySelector('[data-point-tooltip]');
if (tooltip) { tooltip.hidden = !visible; }
const svg = panel.querySelector('svg');
if (svg) {
for (const tick of svg.querySelectorAll('[data-x-tick]')) {
tick.querySelector('text').setAttribute('visibility', visible && Math.abs(Number(tick.querySelector('text').getAttribute('x')) - Number(active.dataset.cx)) < 36 ? 'hidden' : 'visible');
}
for (const tick of svg.querySelectorAll('[data-y-tick]')) {
tick.querySelector('text').setAttribute('visibility', visible && Math.abs(Number(tick.querySelector('text').getAttribute('y')) - 4 - Number(active.dataset.cy)) < 16 ? 'hidden' : 'visible');
}
}
if (visible) {
const x = active.dataset.cx, y = active.dataset.cy;
const horizontal = crosshair.querySelector('[data-crosshair-horizontal]');
horizontal.setAttribute('x2', x);
horizontal.setAttribute('y1', y);
horizontal.setAttribute('y2', y);
const vertical = crosshair.querySelector('[data-crosshair-vertical]');
vertical.setAttribute('x1', x);
vertical.setAttribute('x2', x);
vertical.setAttribute('y1', y);
vertical.setAttribute('y2', '300');
horizontal.setAttribute('stroke-opacity', '0.6');
vertical.setAttribute('stroke-opacity', '0.6');
const xBadge = crosshair.querySelector('[data-x-readout]');
const yBadge = crosshair.querySelector('[data-y-readout]');
const badge = (node, x, y, text) => {
const width = text.length * 7 + 12;
node.querySelector('rect').setAttribute('x', x - width / 2);
node.querySelector('rect').setAttribute('y', y - 10);
node.querySelector('rect').setAttribute('width', width);
node.querySelector('text').setAttribute('x', x);
node.querySelector('text').setAttribute('y', y + 4);
node.querySelector('text').textContent = text;
};
badge(xBadge, Number(x), 318, active.dataset.throughput);
badge(yBadge, 29, Number(y), active.dataset.latency);
if (tooltip) {
tooltip.querySelector('strong').textContent = active.dataset.instance;
tooltip.querySelector('span').textContent = active.dataset.scenario;
const width = Number(svg.viewBox.baseVal.width);
tooltip.style.left = Math.max(6, Math.min(width - tooltip.offsetWidth - 6, Number(x) - tooltip.offsetWidth / 2)) + 'px';
const below = Number(y) + Number(active.dataset.radius) + 10;
tooltip.style.top = (below + tooltip.offsetHeight < 300 ? below : Number(y) - Number(active.dataset.radius) - tooltip.offsetHeight - 10) + 'px';
}
}
}
inspector.hidden = !pinned;
if (!active) { return; }
for (const field of ['label', 'throughput', 'latency', 'price', 'provenance', 'workload']) {
root.querySelector('[data-detail=' + field + ']').textContent = active.dataset[field];
}
root.querySelector('[data-detail-swatch]').style.background = active.dataset.color;
const isSelected = active.dataset.recipe === selectedRecipe();
root.querySelector('[data-selection-status]').textContent = isSelected ? 'Selected configuration' : 'Preview configuration';
const actionLabel = isSelected ? 'Selected' : 'Use this configuration';
if (applyButton.textContent !== actionLabel) { applyButton.textContent = actionLabel; }
applyButton.disabled = isSelected;
applyButton.style.opacity = isSelected ? '0.65' : '1';
};
const activate = (point) => {
updateFilters(point);
pinned = point;
localSelection = point.dataset.recipe;
layout();
if (configuration) {
configuration.dispatchEvent(new CustomEvent('selectconfiguration', {detail: point.dataset.recipe}));
}
render();
};
for (const point of points) {
point.addEventListener('pointerenter', () => { preview = point; render(); });
point.addEventListener('focus', () => { preview = point; render(); });
point.addEventListener('blur', () => { if (preview === point) { preview = null; render(); } });
point.addEventListener('pointerleave', () => { preview = null; render(); });
point.addEventListener('click', () => activate(point));
point.addEventListener('keydown', (event) => {
if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); activate(point); }
if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(event.key)) {
event.preventDefault();
const available = visiblePoints();
const step = event.key === 'ArrowLeft' || event.key === 'ArrowUp' ? -1 : 1;
available[(available.indexOf(point) + step + available.length) % available.length].focus();
}
if (event.key === 'Escape') { preview = null; pinned = null; point.blur(); render(); }
});
}
applyButton.addEventListener('click', () => {
const available = visiblePoints();
const active = preview || pinned || available.filter(matches)[0];
if (active) { activate(active); }
});
root.addEventListener('pointerleave', () => {
if (!root.contains(document.activeElement)) { preview = null; render(); }
});
root.addEventListener('focusout', () => {
queueMicrotask(() => { if (!root.contains(document.activeElement)) { preview = null; render(); } });
});
const sync = () => { preview = null; render(); };
if (configuration) { configuration.addEventListener('configurationchange', sync); }
for (const select of [instanceFilter, scenarioFilter]) {
select.addEventListener('change', () => { updateFilters(); layout(); render(); });
}
reset.addEventListener('click', () => {
instanceFilter.value = ''; scenarioFilter.value = ''; workload.value = '';
updateFilters(); layout(); render(); instanceFilter.focus();
});
workload.addEventListener('change', () => {
for (const panel of panels) { panel.hidden = panel.dataset.performanceSuite !== workload.value; }
updateRows();
pinned = null;
preview = null;
layout();
render();
});
workload.value = '';
updateFilters();
layout();
render();
const observer = new ResizeObserver(() => { layout(); render(); });
observer.observe(root);
return () => {
observer.disconnect();
if (configuration) { configuration.removeEventListener('configurationchange', sync); }
};
}
""".split()
)


def _nominal(value: object) -> str:
    return _fmt(value) if _number(value) else "not recorded"


def _point(recipe: dict, metric: dict) -> dict | None:
    instance = recipe.get("instance") or {}
    measured = recipe.get("measured") or {}
    price = instance.get("price_per_hour_usd")
    throughput, latency = metric.get("output_throughput"), metric.get("median_ttft_ms")
    if not (
        measured.get("region") and measured.get("date") and instance.get("type")
        and recipe.get("recipe_name") and instance.get("price_region", "us-east-1") == "us-east-1"
        and _number(price, positive=True) and _number(throughput) and _number(latency)
    ):
        return None
    scenario = (recipe.get("scenario") or {}).get("label") or "Balanced"
    if scenario == "Default":
        scenario = "Balanced"
    label = f"{instance['type']} - {scenario}"
    details = (
        f"{label}; output throughput: {_fmt(throughput)} tokens/s; median TTFT: {_fmt(latency / 1000)} s; "
        f"instance price: ${price:,.4f}/h (us-east-1); workload: {metric['suite']}; "
        f"nominal input tokens: {_nominal(metric.get('input_tokens'))}; "
        f"nominal output tokens: {_nominal(metric.get('output_tokens'))}; "
        f"concurrency: {_nominal(metric.get('concurrency'))}; "
        f"measured in {measured['region']} on {measured['date']}"
    )
    return {
        "recipe": recipe.get("choice", recipe["recipe_name"]), "instance": instance["type"], "label": label, "scenario": scenario,
        "details": details, "x": throughput, "y": latency / 1000, "price": price,
        "throughput": _fmt(throughput), "latency": _fmt(latency / 1000),
        "provenance": f"{measured['date']}, {measured['region']}",
        "workload": f"{_nominal(metric.get('concurrency'))} concurrent requests, "
                    f"{_nominal(metric.get('input_tokens'))} input / {_nominal(metric.get('output_tokens'))} output tokens",
    }


def _svg(points: list[dict], suite: str, max_price: float, colors: dict[str, str]) -> list[str]:
    xmax = _limit(max(point["x"] for point in points))
    ymax = _limit(max(point["y"] for point in points))
    left, top, width, height = 58, 45, 638, 255
    lines = [
        f'<svg data-performance-chart data-xmax="{xmax}" data-ymax="{ymax}" xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 720 360" role="group" aria-label="{esc(suite)}: output throughput and median time to first token" '
        'style="display:block;width:100%;height:360px;overflow:visible" fill="var(--fg)">',
        '<text x="58" y="24" font-size="12" font-weight="600" fill="var(--fg)">Time to first token (s)</text>',
    ]
    for tick in range(5):
        ratio = tick / 4
        x, y = left + width * ratio, top + height * ratio
        lines += [
            f'<g data-x-tick="{ratio}"><line x1="{x}" x2="{x}" y1="{top}" y2="{top + height}" stroke="var(--border)" stroke-opacity="0.35" stroke-dasharray="2 5" />'
            f'<text x="{x}" y="320" text-anchor="middle" font-size="13" fill="var(--muted)">{_fmt(xmax * ratio)}</text></g>',
            f'<g data-y-tick="{ratio}"><line x1="{left}" x2="{left + width}" y1="{y}" y2="{y}" stroke="var(--border)" stroke-opacity="0.55" />'
            f'<text x="46" y="{y + 4}" text-anchor="end" font-size="13" fill="var(--muted)">{_fmt(ymax * ratio)}</text></g>',
        ]
    lines += [
        f'<path data-axis d="M {left} {top} V {top + height} H {left + width}" fill="none" stroke="var(--border)" />',
        '<text data-x-label x="377" y="345" text-anchor="middle" font-size="13" fill="var(--muted)">Output throughput (tokens/s)</text>',
        '<g data-crosshair opacity="0" pointer-events="none" stroke="var(--fg)" stroke-dasharray="3 5">'
        '<line data-crosshair-horizontal x1="58" x2="58" y1="36" y2="36" />'
        '<line data-crosshair-vertical x1="58" x2="58" y1="36" y2="300" />'
        '<g data-x-readout stroke="none"><rect height="20" rx="4" fill="var(--fg)" /><text font-size="12" text-anchor="middle" fill="var(--surface)"></text></g>'
        '<g data-y-readout stroke="none"><rect height="20" rx="4" fill="var(--fg)" /><text font-size="12" text-anchor="middle" fill="var(--surface)"></text></g></g>',
    ]
    for point in points:
        x = left + width * point["x"] / xmax
        y = top + height * point["y"] / ymax
        radius = 10 * math.sqrt(point["price"] / max_price)
        color = colors[point["scenario"]]
        attributes = {
            "x": point["x"], "y": point["y"], "radius": radius, "color": color, "scenario": point["scenario"],
            "label": point["label"], "throughput": point["throughput"], "latency": point["latency"],
            "price": f"${point['price']:,.2f}", "provenance": point["provenance"], "workload": point["workload"],
        }
        data = " ".join(f'data-{key}="{esc(value)}"' for key, value in attributes.items())
        lines += [
            f'<g tabindex="0" role="button" aria-label="{esc(point["details"])}. Select configuration." aria-pressed="false" '
            f'data-recipe="{esc(point["recipe"])}" data-instance="{esc(point["instance"])}" {data} style="cursor:pointer;outline:none">',
            f'<title>{esc(point["details"])}</title>',
            f'<circle data-bubble cx="{x}" cy="{y}" r="{radius:.6f}" fill="{color}" fill-opacity="0.65" stroke="{color}" stroke-width="2" />',
            f'<circle data-ring cx="{x}" cy="{y}" r="{radius + 3:.6f}" fill="none" stroke="var(--fg)" stroke-width="1.5" opacity="0" pointer-events="none" />',
            f'<circle cx="{x}" cy="{y}" r="{max(24, radius + 6)}" fill="transparent" />',
            f'<text data-point-label x="{x}" y="{y - radius - 12}" text-anchor="middle" font-size="13" fill="var(--fg)" '
            f'stroke="var(--plot)" stroke-width="4" paint-order="stroke" font-weight="700" opacity="0" pointer-events="none">${point["price"]:,.2f}/h</text>',
            "</g>",
        ]
    return [*lines, "</svg>"]


def _inspector(point: dict) -> list[str]:
    cells = []
    for field, title, value, unit in (
        ("throughput", "Throughput", point["throughput"], "tokens/s"),
        ("latency", "First token", point["latency"], "seconds"),
        ("price", "Instance price", f"${point['price']:,.2f}", "/hour"),
    ):
        cells.append(
            '<div><dt style="font-size:12px;color:var(--muted);margin:0 0 5px">'
            f'{title}</dt><dd style="margin:0;font-size:clamp(16px,3vw,20px);line-height:1.2;font-variant-numeric:tabular-nums">'
            f'<span data-detail="{field}">{esc(value)}</span>'
            f'<span style="display:block;white-space:nowrap;font-size:12px;color:var(--muted);margin-top:4px">{unit}</span></dd></div>'
        )
    return [
        '<div data-inspector role="status" aria-live="polite" style="border-top:1px solid var(--border);padding:16px 20px">',
        '<div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap">',
        '<div style="min-width:0"><div data-selection-status style="font-size:12px;color:var(--muted);margin-bottom:5px">Preview configuration</div>'
        '<div style="display:flex;align-items:center;gap:8px">'
        '<span data-detail-swatch style="width:8px;height:8px;border-radius:2px;flex-shrink:0;background:var(--c1)"></span>'
        f'<span data-detail="label" style="font-weight:600;overflow-wrap:anywhere">{esc(point["label"])}</span></div></div>',
        '<button type="button" data-use-configuration style="font:inherit;font-size:13px;font-weight:600;cursor:pointer;'
        'background:var(--action);color:var(--action-ink);border:1px solid transparent;border-radius:6px;padding:8px 12px">Use this configuration</button>',
        "</div>",
        f'<dl style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:18px 0 0">{"".join(cells)}</dl>',
        "</div>",
    ]


def performance_plot(recipes: list[dict]) -> list[str]:
    """Compare publication-eligible rows using paired metrics, never estimates."""
    suites: dict[str, list[dict]] = {}
    labels = {}
    has_use_cases = any(metric.get("suite") == "use-case" for recipe in recipes for metric in recipe.get("metrics") or [])
    for recipe in recipes:
        for metric in recipe.get("metrics") or []:
            if has_use_cases and metric.get("suite") != "use-case":
                continue
            suite = metric.get("suite")
            if not isinstance(suite, str) or not suite:
                continue
            concurrency = _nominal(metric.get("concurrency"))
            # Use cases and the plain concurrency suites share one chart per concurrency; shaped workloads keep their own.
            if suite in _CONCURRENCY_SUITES and _number(metric.get("concurrency"), positive=True):
                scope = f"concurrency:{int(metric['concurrency'])}"
                labels[scope] = f"{concurrency} concurrent requests"
            else:
                scope = f"{suite} (concurrency: {concurrency})"
                labels[scope] = f"{_WORKLOADS.get(suite, suite)} / {concurrency} concurrent"
            point = _point(recipe, metric)
            suites.setdefault(scope, [])
            if point is not None:
                if "slo_met" in metric:
                    target = "met" if metric["slo_met"] else "not met"
                    point["details"] += f"; latency targets {target}"
                    point["workload"] = f"{concurrency} concurrent requests, {point['scenario']} use case, latency targets {target}"
                suites[scope].append(point)
    if not any(suites.values()):
        return [
            '<p style="font-size:13px">Performance comparison is unavailable: paired latency and throughput measurements or instance pricing are missing.</p>',
            "",
        ]
    ordered = sorted(suites, key=lambda scope: (
        not suites[scope], not scope.startswith("concurrency:"), int(scope.split(":")[1]) if scope.startswith("concurrency:") else 0, scope,
    ))
    scenarios = sorted({point["scenario"] for points in suites.values() for point in points})
    use_case_colors = {"Balanced": 1, "General purpose": 1, "Long context": 3, "Low latency": 4, "Maximum throughput": 5}
    colors = {scenario: f"var(--c{use_case_colors.get(scenario, index % 6 + 1)})" for index, scenario in enumerate(scenarios)}
    max_price = max(point["price"] for points in suites.values() for point in points)
    first = next(point for suite in ordered for point in suites[suite])
    lines = [
        f'<div data-performance-plot style="{_THEME}" {{@attach {_SCRIPT}}}>',
        "",
        '<section data-comparison-card style="border:1px solid var(--border);border-radius:16px;background:var(--surface);overflow:hidden">',
        "",
        '<div style="padding:20px clamp(14px,3vw,26px);border-bottom:1px solid var(--border);background:var(--plot);display:flex;flex-wrap:wrap;gap:12px 18px;align-items:end">',
        '<label style="flex:1;min-width:120px;font-size:13px;font-weight:600">Instance type'
        '<select name="compare-instance" style="display:block;min-height:42px;width:100%;margin-top:5px;padding:8px 12px;font:inherit;font-weight:400;color:var(--fg);background:var(--surface);border:1px solid var(--border);border-radius:7px"><option value="">All instances</option></select></label>',
        '<label style="flex:1;min-width:120px;font-size:13px;font-weight:600">Use case'
        '<select name="compare-scenario" style="display:block;min-height:42px;width:100%;margin-top:5px;padding:8px 12px;font:inherit;font-weight:400;color:var(--fg);background:var(--surface);border:1px solid var(--border);border-radius:7px"><option value="">All use cases</option></select></label>',
        '<button type="button" data-reset-comparison style="font:inherit;font-size:13px;color:var(--c1);background:none;border:0;padding:11px 4px;cursor:pointer">Reset filters</button></div>',
        '<div style="padding:24px clamp(14px,3vw,26px) 0">',
        '<div style="font-size:22px;font-weight:650;line-height:1.25;letter-spacing:-0.035em">Throughput vs. latency</div>'
        '<div data-point-count aria-live="polite" style="font-size:13px;color:var(--muted);margin-top:6px">Measured configurations</div>',
        '<label style="display:flex;flex-direction:column;gap:5px;font-size:12px;color:var(--muted);margin-top:14px;max-width:290px">Concurrent requests'
        '<select name="performance-suite" style="font:inherit;font-size:13px;color:var(--fg);background:var(--raised);'
        'border:1px solid var(--border);border-radius:7px;padding:8px 12px;min-height:40px;max-width:100%">',
        *[f'<option value="{esc(suite)}">{esc(labels[suite])}</option>' for suite in ordered],
        "</select></label></div>",
        "",
        '<div data-chart-workspace style="display:grid;grid-template-columns:minmax(0,1fr);gap:22px;padding:19px clamp(12px,3vw,26px) 23px">',
        '<div style="min-width:0">',
    ]
    for index, suite in enumerate(ordered):
        points = suites[suite]
        lines += [f'<div data-performance-suite="{esc(suite)}" data-workload-label="{esc(labels[suite])}"{" hidden" if index else ""}>', ""]
        if points:
            lines += [
                '<div style="position:relative;background:var(--plot);border:1px solid var(--border);border-radius:10px;overflow:hidden">',
                *_svg(points, suite, max_price, colors),
                '<div data-point-tooltip hidden aria-hidden="true" style="position:absolute;pointer-events:none;background:var(--surface);border:1px solid var(--border);border-radius:7px;padding:7px 11px;font-size:12px;line-height:1.45;color:var(--muted);max-width:calc(100% - 12px);box-shadow:0 3px 12px color-mix(in srgb,var(--fg) 8%,transparent)"><strong style="display:block;color:var(--fg);font-size:13px"></strong><span></span></div></div>',
            ]
        else:
            lines += ['<p style="padding:12px 20px;color:var(--muted)">Performance comparison is unavailable for this workload.</p>']
        lines += ["", "</div>", ""]
    legend = "".join(
        f'<span style="display:inline-flex;align-items:center;gap:9px;font-size:13px"><span style="width:11px;height:11px;border-radius:50%;'
        f'border:2px solid {colors[scenario]};background:color-mix(in srgb,{colors[scenario]} 30%,var(--surface));flex-shrink:0"></span>{esc(scenario)}</span>' for scenario in scenarios
    )
    lines += [
        '</div><aside style="min-width:0;padding:6px 0 0 3px" aria-label="Chart guide">',
        '<div style="font-size:14px;font-weight:600">Use case</div>',
        f'<div data-chart-legend style="display:grid;gap:11px;margin:13px 0 20px;flex-wrap:wrap">{legend}</div>',
        '<div style="border-top:1px solid var(--border);padding-top:15px;margin-top:16px">'
        '<div style="font-size:14px;font-weight:600">Hourly cost</div>'
        '<div aria-hidden="true" style="display:flex;align-items:end;gap:6px;margin:10px 0">'
        '<i style="width:11px;height:11px;border:1.5px solid var(--muted);border-radius:50%;background:var(--plot)"></i>'
        '<i style="width:18px;height:18px;border:1.5px solid var(--muted);border-radius:50%;background:var(--plot)"></i>'
        '<i style="width:25px;height:25px;border:1.5px solid var(--muted);border-radius:50%;background:var(--plot)"></i></div>'
        '<p style="font-size:13px;line-height:1.55;color:var(--muted);margin:0">Bubble area is proportional to the instance price in USD per hour.</p></div>',
        '<div style="border-top:1px solid var(--border);padding-top:15px;margin-top:16px">'
        '<div style="font-size:14px;font-weight:600">How to read the chart</div>'
        '<p style="font-size:13px;line-height:1.55;color:var(--muted);margin:6px 0 0">Higher points return the first token sooner. Points farther right produce more output tokens per second.</p></div>',
        '</aside></div>',
        '<p data-inspection-hint style="padding:12px clamp(14px,3vw,26px);border-top:1px solid var(--border);font-size:13px;color:var(--muted);margin:0">Hover to inspect. Click or tap a point to set the filters and select its deployment configuration, or press Enter when it has focus.</p>',
        *_inspector(first),
        '</section>',
        '<details style="margin-top:16px;border:1px solid var(--border);border-radius:16px;background:var(--surface);overflow:hidden">',
        '<summary style="cursor:pointer;padding:17px 26px;font-size:15px;font-weight:600">Configuration data</summary>',
        '<div tabindex="0" role="region" aria-label="Configuration data for the current filters" style="overflow:auto">',
        '<table style="width:100%;border-collapse:collapse;font-size:13px;font-variant-numeric:tabular-nums;margin:0"><thead><tr>',
        *[f'<th style="padding:10px 15px;border-top:1px solid var(--border);text-align:left;white-space:nowrap;font-size:12px;color:var(--muted);background:var(--plot)">{label}</th>' for label in ("Instance type", "Use case", "Output tokens/s", "First token (s)", "USD/hour")],
        '</tr></thead><tbody>',
        *[
            f'<tr data-configuration-row data-suite="{esc(suite)}" data-instance="{esc(point["instance"])}" data-scenario="{esc(point["scenario"])}">'
            + "".join(
                f'<td style="padding:10px 15px;border-top:1px solid var(--border);white-space:nowrap;'
                f'text-align:{"right" if index > 1 else "left"}">{esc(value)}</td>'
                for index, value in enumerate((
                    point["instance"], point["scenario"], point["throughput"], point["latency"],
                    format(point["price"], ",.2f"),
                ))
            )
            + '</tr>'
            for suite in ordered for point in suites[suite]
        ],
        '</tbody></table></div></details>',
        '<details style="margin-top:12px;padding:12px 4px;font-size:12px;color:var(--muted)">'
        '<summary style="cursor:pointer">Measurement details</summary>'
        f'<p data-detail="workload">{esc(first["workload"])}</p>'
        f'<p data-detail="provenance">{esc(first["provenance"])}</p>'
        '<p>Each use case can have different prompt lengths and measured load levels. A missing point means there is no measurement at this load, not that the deployment is unavailable. '
        'Prices are for us-east-1. Latency is median time to first token, not full answer time. '
        '<a href="./methodology#how-to-read-the-metrics" style="color:var(--c1)">How to read the metrics</a></p></details>',
        "", "</div>", "",
    ]
    return lines
