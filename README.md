# scapy

Python and Scapy learning environment for authorized network analysis.

## Local setup (macOS/Linux)

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -c 'import scapy; print(scapy.__version__)'
```

The virtual environment and packet capture files are intentionally excluded from Git. Only use the tools on systems and networks you own or have explicit permission to examine.
