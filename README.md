# Proiect Pachete Software - eMAG

Acest proiect analizeaza activitatea companiei eMAG folosind:

- o aplicatie interactiva `Streamlit` pentru partea Python;
- un script `SAS` pentru prelucrare, raportare si analiza statistica.

## Structura

- `data/` - date simulate realist pentru analiza
- `app/` - aplicatia Streamlit multi-page
- `sas/` - scriptul SAS
- `docs/` - suport pentru raportul final

## Pornire rapida

1. Instalare dependinte:

```powershell
pip install -r requirements.txt
```

2. Generare date:

```powershell
python generate_data.py
```

3. Pornire aplicatie:

```powershell
streamlit run app/Home.py
```
