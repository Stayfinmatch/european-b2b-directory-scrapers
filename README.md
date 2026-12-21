# European, UK & Swiss Regulated B2B Registry Connectors

Structured connectors and zero-dependency Python 3 CLI for statutory professional boards across the UK, Germany, France, the Netherlands, Austria, and Switzerland (`https://b2b.skdatalabs.com/docs`):

- **United Kingdom**: `SRA` Solicitors, `FCA` Financial Services Register, `ARB` Architects, `BACP` Therapists, `Propertymark`
- **DACH (`DE`, `AT`, `CH`)**: `Steuerberater` Tax Advisors, `Anwaltauskunft` Lawyers, `KSW` Austria, `Doktor.ch` Swiss Physicians
- **France & Benelux**: `Ordre des Experts-Comptables`, `ADEME RGE` Certified Installers, `NOvA` Netherlands Bar

## Run Offline Unit Tests & Query Live Registry Catalog

Run offline unit tests (`macOS zsh` & `Linux bash` ready):

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```

Query the live 46-registry catalog & deterministic `$0.00` schema fixture:

```bash
curl -fsSL -w "\n" "https://b2b.skdatalabs.com/v1/b2b/registries"
curl -fsSL -w "\n" "https://b2b.skdatalabs.com/v1/b2b/leads?sample=1"
```

## Documentation & Dataset Mirrors

- **B2B Registries API Reference**: [https://b2b.skdatalabs.com/docs](https://b2b.skdatalabs.com/docs)
- **50 Public Hugging Face Datasets**: [https://huggingface.co/SkDataLabs](https://huggingface.co/SkDataLabs)
- **License**: MIT (`LICENSE`)
