import re

RELEASED = "released"
BETA = "beta"
PREVIEW = "preview"

# order in which release statuses are listed in generated files
RELEASE_STATUS_ORDER = {RELEASED: 0, BETA: 1, PREVIEW: 2}

# Schemas live in versioned directories (v1, v2, ...). Anything else under
# jsonschema/ (catalog.json, sloCategories.json, examples, ...) is not a schema.
VERSION_DIR = re.compile(r'^v\d+$')

# Versions published to catalog.json and the README event catalog. Schemas in
# other version directories are still validated, just not published.
PUBLISHED_VERSIONS = {"v2"}

EVENTS = "cloudeventTypes"
METRICS = "metricNames"
ALERTS = "alertNames"

README = {
    EVENTS: "Events",
    METRICS: "Metrics",
    ALERTS: "Alerts"    
}
