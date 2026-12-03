"""Render measured configuration comparisons without browser chart dependencies."""

from __future__ import annotations

import html
import math


_THEME = (
    "--fg:light-dark(var(--color-gray-900),var(--color-gray-100));"
    "--muted:light-dark(var(--color-gray-600),var(--color-gray-400));"
    "--border:light-dark(var(--color-gray-200),var(--color-gray-700));"
    "--surface:light-dark(var(--color-white,white),var(--color-gray-900));"
    "--plot:light-dark(var(--color-gray-50),color-mix(in srgb,var(--color-gray-900) 30%,transparent));"
    "--raised:light-dark(var(--color-white,white),var(--color-gray-900));"
    "--c1:light-dark(var(--color-blue-600),var(--color-blue-400));"
    "--c2:light-dark(var(--color-violet-600),var(--color-violet-400));"
    "--c3:light-dark(var(--color-orange-600),var(--color-orange-400));"
    "--c4:light-dark(var(--color-emerald-600),var(--color-emerald-400));"
    "--c5:light-dark(var(--color-pink-600),var(--color-pink-400));"
    "--c6:light-dark(var(--color-cyan-600),var(--color-cyan-400));"
    "--action:var(--color-blue-600);--action-ink:var(--color-white,white);"
    "font-family:inherit;font-size:14px;line-height:1.5;color:var(--fg);"
    "background:transparent;border:1px solid var(--border);border-radius:8px;margin:20px 0;"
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
let pinned = null;
const matches = point => (!instanceFilter.value || point.dataset.instance === instanceFilter.value)
&& (!scenarioFilter.value || point.dataset.scenario === scenarioFilter.value);
const refill = (select, values, placeholder) => {
const previous = select.value;
select.replaceChildren(new Option(placeholder, ''), ...values.map(value => new Option(value, value)));
select.value = values.includes(previous) ? previous : '';
};
const updateFilters = () => {
refill(instanceFilter, [...new Set(points.filter(point => !scenarioFilter.value || point.dataset.scenario === scenarioFilter.value)
.map(point => point.dataset.instance))], 'All instances');
refill(scenarioFilter, [...new Set(points.filter(point => !instanceFilter.value || point.dataset.instance === instanceFilter.value)
.map(point => point.dataset.scenario))], 'All use cases');
const previous = workload.value;
const options = panels.map(panel => {
const matching = Array.from(panel.querySelectorAll('g[data-recipe]')).filter(matches);
return {panel, count: new Set(matching.map(point => point.dataset.recipe)).size};
}).filter(item => item.count);
workload.replaceChildren(...options.map(item => new Option(item.panel.dataset.workloadLabel + ' (' + item.count + ' configuration' + (item.count === 1 ? '' : 's') + ')', item.panel.dataset.performanceSuite)));
workload.value = options.some(item => item.panel.dataset.performanceSuite === previous) ? previous
: options.reduce((best, item) => !best || item.count > best.count ? item : best, null)?.panel.dataset.performanceSuite || '';
for (const panel of panels) { panel.hidden = panel.dataset.performanceSuite !== workload.value; }
reset.disabled = !instanceFilter.value && !scenarioFilter.value;
pinned = null;
preview = null;
};
let preview = null;
let localSelection = null;
const selectedRecipe = () => configuration ? configuration.dataset.recipe : localSelection;
const visiblePoints = () => points.filter(point => !point.closest('[data-performance-suite]').hidden);
const layout = () => {
for (const svg of root.querySelectorAll('[data-performance-chart]')) {
const width = Math.max(280, svg.parentElement.clientWidth || 680);
const left = 58, right = width - 24, top = 36, bottom = 258;
svg.setAttribute('viewBox', '0 0 ' + width + ' 320');
for (const tick of svg.querySelectorAll('[data-x-tick]')) {
const x = left + Number(tick.dataset.xTick) * (right - left);
tick.querySelector('line').setAttribute('x1', x);
tick.querySelector('line').setAttribute('x2', x);
tick.querySelector('text').setAttribute('x', x);
}
for (const tick of svg.querySelectorAll('[data-y-tick]')) {
tick.querySelector('line').setAttribute('x2', right);
}
svg.querySelector('[data-axis]').setAttribute('d', 'M ' + left + ' ' + top + ' V ' + bottom + ' H ' + right);
svg.querySelector('[data-x-label]').setAttribute('x', (left + right) / 2);
svg.querySelector('[data-x-label]').textContent = width < 440 ? 'Output tokens/s →' : 'Output tokens / second, higher is better →';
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
label.setAttribute('y', y < top + 44 ? y + Number(point.dataset.radius) + 22 : y - Number(point.dataset.radius) - 12);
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
point.setAttribute('opacity', matching || focused ? '1' : '0.2');
point.querySelector('[data-bubble]').setAttribute('fill-opacity', focused ? '0.85' : matching ? '0.55' : '0.25');
point.querySelector('[data-ring]').setAttribute('opacity', focused ? '1' : '0');
point.querySelector('[data-point-label]').setAttribute('opacity', focused ? '1' : '0');
point.setAttribute('aria-pressed', point === pinned ? 'true' : 'false');
}
for (const panel of panels) {
const crosshair = panel.querySelector('[data-crosshair]');
if (!crosshair) { continue; }
const visible = active && !panel.hidden && panel.contains(active);
crosshair.setAttribute('opacity', visible ? '0.55' : '0');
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
}
}
inspector.hidden = !active;
root.querySelector('[data-inspection-hint]').hidden = !!active;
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
preview = null;
localSelection = point.dataset.recipe;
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
const pin = () => { pinned = pinned === point ? null : point; preview = null; render(); };
point.addEventListener('click', pin);
point.addEventListener('keydown', (event) => {
if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); pin(); }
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
    left, top, width, height = 58, 36, 638, 222
    lines = [
        f'<svg data-performance-chart data-xmax="{xmax}" data-ymax="{ymax}" xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 720 320" role="group" aria-label="{esc(suite)}: output throughput and median time to first token" '
        'style="display:block;width:100%;height:320px;overflow:visible" fill="var(--fg)">',
        '<text x="58" y="18" font-size="13" fill="var(--muted)">First token (s), faster ↑</text>',
    ]
    for tick in range(5):
        ratio = tick / 4
        x, y = left + width * ratio, top + height * ratio
        lines += [
            f'<g data-x-tick="{ratio}"><line x1="{x}" x2="{x}" y1="{top}" y2="{top + height}" stroke="var(--border)" stroke-opacity="0.35" stroke-dasharray="2 5" />'
            f'<text x="{x}" y="280" text-anchor="middle" font-size="13" fill="var(--muted)">{_fmt(xmax * ratio)}</text></g>',
            f'<g data-y-tick="{ratio}"><line x1="{left}" x2="{left + width}" y1="{y}" y2="{y}" stroke="var(--border)" stroke-opacity="0.55" />'
            f'<text x="46" y="{y + 4}" text-anchor="end" font-size="13" fill="var(--muted)">{_fmt(ymax * ratio)}</text></g>',
        ]
    lines += [
        f'<path data-axis d="M {left} {top} V {top + height} H {left + width}" fill="none" stroke="var(--border)" />',
        '<text data-x-label x="377" y="310" text-anchor="middle" font-size="13" fill="var(--muted)">Output tokens / second, higher is better →</text>',
        '<g data-crosshair opacity="0" pointer-events="none" stroke="var(--fg)" stroke-dasharray="3 5">'
        '<line data-crosshair-horizontal x1="58" x2="58" y1="36" y2="36" />'
        '<line data-crosshair-vertical x1="58" x2="58" y1="36" y2="258" /></g>',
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
            f'stroke="var(--surface)" stroke-width="4" paint-order="stroke" opacity="0" pointer-events="none">{esc(point["label"])}</text>',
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
    colors = {scenario: f"var(--c{index % 6 + 1})" for index, scenario in enumerate(scenarios)}
    max_price = max(point["price"] for points in suites.values() for point in points)
    first = next(point for suite in ordered for point in suites[suite])
    lines = [
        f'<div data-performance-plot style="{_THEME}" {{@attach {_SCRIPT}}}>',
        "",
        '<div style="padding:16px 20px;border-bottom:1px solid var(--border);display:flex;flex-wrap:wrap;gap:12px;align-items:end">',
        '<label style="flex:1;min-width:140px;font-size:13px">Instance type'
        '<select name="compare-instance" style="display:block;width:100%;margin-top:5px;padding:8px;font:inherit;color:var(--fg);background:var(--surface);border:1px solid var(--border);border-radius:6px"><option value="">All instances</option></select></label>',
        '<label style="flex:1;min-width:140px;font-size:13px">Use case'
        '<select name="compare-scenario" style="display:block;width:100%;margin-top:5px;padding:8px;font:inherit;color:var(--fg);background:var(--surface);border:1px solid var(--border);border-radius:6px"><option value="">All use cases</option></select></label>',
        '<button type="button" data-reset-comparison style="font:inherit;font-size:13px;color:var(--c1);background:none;border:0;padding:8px;cursor:pointer">Reset filters</button></div>',
        '<div style="padding:18px 20px 14px;display:flex;align-items:flex-start;justify-content:space-between;gap:16px;flex-wrap:wrap">',
        '<div><div style="font-size:16px;font-weight:600;letter-spacing:-0.02em">Performance</div>'
        '<div data-point-count style="font-size:12px;color:var(--muted);margin-top:4px">Measured configurations</div></div>',
        '<label style="display:flex;flex-direction:column;gap:5px;font-size:12px;color:var(--muted)">Concurrent requests'
        '<select name="performance-suite" style="font:inherit;font-size:13px;color:var(--fg);background:var(--raised);'
        'border:1px solid var(--border);border-radius:6px;padding:7px 10px;max-width:100%">',
        *[f'<option value="{esc(suite)}">{esc(labels[suite])}</option>' for suite in ordered],
        "</select></label></div>",
        "",
    ]
    for index, suite in enumerate(ordered):
        points = suites[suite]
        lines += [f'<div data-performance-suite="{esc(suite)}" data-workload-label="{esc(labels[suite])}"{" hidden" if index else ""}>', ""]
        if points:
            lines += [
                '<div style="margin:0 12px;background:var(--plot);border-radius:4px;padding:8px 0">',
                *_svg(points, suite, max_price, colors), "</div>",
            ]
        else:
            lines += ['<p style="padding:12px 20px;color:var(--muted)">Performance comparison is unavailable for this workload.</p>']
        lines += ["", "</div>", ""]
    legend = "".join(
        f'<span style="display:inline-flex;align-items:center;gap:6px"><span style="width:8px;height:8px;border-radius:2px;'
        f'background:{colors[scenario]}"></span>{esc(scenario)}</span>' for scenario in scenarios
    )
    lines += [
        '<div style="padding:12px 20px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:12px;color:var(--muted)">'
        f'<div style="display:flex;gap:14px;flex-wrap:wrap">{legend}</div>'
        '<span>Bubble area = hourly price (USD)</span></div>',
        '<p data-inspection-hint style="padding:0 20px;font-size:13px;color:var(--muted)">Hover to inspect. Click or press Enter to pin a point, then choose Use this configuration to deploy it.</p>',
        *_inspector(first),
        '<details style="border-top:1px solid var(--border);padding:12px 20px;font-size:12px;color:var(--muted)">'
        '<summary style="cursor:pointer">Measurement details</summary>'
        f'<p data-detail="workload">{esc(first["workload"])}</p>'
        f'<p data-detail="provenance">{esc(first["provenance"])}</p>'
        '<p>Each use case can have different prompt lengths and measured load levels. A missing point means there is no measurement at this load, not that the deployment is unavailable. '
        'Prices are for us-east-1. Latency is median time to first token, not full answer time. '
        '<a href="./methodology#how-to-read-the-metrics" style="color:var(--c1)">How to read the metrics</a></p></details>',
        "", "</div>", "",
    ]
    return lines
