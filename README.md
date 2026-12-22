# Python mini-projects

Two small command-line programs, packaged with tests.

| Command | What it does |
| --- | --- |
| `query-complexity` | Rates how complex a business request is, from 1 to 5, using simple keyword rules |
| `zone-plot` | Draws concentric distance zones around a point with Matplotlib |

![Example zone plot](docs/zones.png)

> The zones are a simplified illustration. They are not measurements and must not be used for safety decisions.

## Run it

Needs Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

query-complexity "Develop a strategic plan, considering cost and ROI"
zone-plot -o zones.png
pytest
```
