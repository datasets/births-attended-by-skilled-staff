# Provenance

Retrieved 23 December 2026 with `python3 scripts/build.py --archive` (User-Agent `DataHub (datahub.io)`). Each file is one unedited answer from the World Bank API, gzipped.

Address: `https://api.worldbank.org/v2/country/all/indicator/<indicator>?format=json&per_page=30000&date=1970:2026`, and `https://api.worldbank.org/v2/country?format=json&per_page=1000` for `countries.json.gz`. The API gives its last update as 16 December 2026.

| File | sha256 |
|---|---|
| SH.STA.BRTC.ZS.json.gz | 7a722b45545ee3d715fd7e2a9db4b62e1954cfee60c5b6b68cf35f9927748cff |
| SH.STA.ANVC.ZS.json.gz | 078c93bc98055d1e4d1107d849c074062e36c2b41b7c2283630166b5469b956d |
| countries.json.gz | 44ac615da80ab54c5b0bbbba5bf9a5320cfc472bcf318fcfcb4c0510cac1cba7 |

## Licence

World Bank series metadata, `https://api.worldbank.org/v2/sources/2/series/SH.STA.BRTC.ZS/metadata?format=json` (the same for SH.STA.ANVC.ZS): "License_Type: CC BY-4.0", "License_URL: https://datacatalog.worldbank.org/public-licenses#cc-by". That page says the licence "allows users to copy, modify and distribute data in any format for any purpose, including commercial use. Users are only obligated to give appropriate credit (attribution) and indicate if they have made any changes, including translations".

Source line in the metadata: "State of the World's Children, UN Children's Fund (UNICEF); Childinfo, UN Children's Fund (UNICEF); Demographic and Health Surveys, Demographic and Health Surveys (DHS) Program".

## Definition and method

UN metadata for SDG indicator 3.1.2 (https://unstats.un.org/sdgs/metadata/files/Metadata-03-01-02.pdf, updated 27 March 2026) says UNICEF and WHO "maintain a joint database", that it is "updated on an annual basis", that surveys ask about births "for a period up to five years before the interview", that reported data for some countries "may include additional categories of trained personnel beyond doctor, nurse and midwife", and that regional and global values are averages weighted by live births, from modelled yearly country estimates.

## Not contacted

data.unicef.org (the producer's data site) and data.worldbank.org show a bot check to scripts. Neither was used for data; everything comes from the World Bank's public API.

## Changes made

Percentages rounded to two decimals; the world, seven regions and four income groups kept, the World Bank's other overlapping groups dropped; two indicators joined on place and year. The indicator for four or more check-ups (SH.STA.ANV4.ZS) was left out: it is above the one-check-up figure in five country-years, which cannot be right.
