# hello-starter

A simple Python starter project with a greeting CLI.

## Usage

```bash
python app.py
python app.py --name "Alice"
python app.py --name "Alice" --style formal
python app.py --name "Bob" --style casual
python app.py --name "Charlie" --style excited
```

### Available Styles

| Style | Example |
|-------|---------|
| `default` | Hello, Alice! |
| `formal` | Good day, Alice. How do you do? |
| `casual` | Hey Alice, what's up? |
| `excited` | OMG Alice!!! SO GREAT TO SEE YOU!!! |

## Development

```bash
pip install -r requirements.txt
python -m pytest
```
