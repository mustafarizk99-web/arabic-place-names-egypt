# Data quality report

## Missing-value policy

Missing values are left empty and never guessed. Population 0 is treated as missing. Places without both an Arabic and an English name are rejected. Unknown governorates are kept and labelled Unknown.

## Missingness in the final data

| column | missing_% |
|---|---|
| place_id | 0.0 |
| arabic_name | 0.0 |
| arabic_normalized | 0.0 |
| english_name | 0.0 |
| governorate | 0.0 |
| feature_code | 0.0 |
| latitude | 0.0 |
| longitude | 0.0 |
| population | 97.6 |
| population_source | 97.6 |
| area_code | 99.7 |
| sources | 0.0 |
| source_modified_utc | 0.0 |

## Duplicates and ranges

- Duplicate place_id: 0
- Same normalized Arabic name in the same governorate (kept, separate IDs): 511
- Latitude: 22.3457 to 31.61166
- Longitude: 25.15793 to 35.59821
- Population: 450 to 10,000,000

## Source defects found

GeoNames Egypt contains records outside Egypt, historical places, non-Arabic-language spellings mixed with Arabic names, and mostly empty population.

## Plots

![missing](figures/01_missing_values.png)

![latitude](figures/02_latitude_before_after.png)

## Profile of the sources before final cleaning

### GeoNames raw: 35031 rows, 0 duplicate rows

| column | missing_% |
|---|---|
| geonameid | 0.0 |
| name | 0.0 |
| asciiname | 0.0 |
| alternatenames | 13.8 |
| latitude | 0.0 |
| longitude | 0.0 |
| feature_class | 0.0 |
| feature_code | 0.0 |
| country_code | 0.0 |
| cc2 | 99.9 |
| admin1_code | 0.6 |
| admin2_code | 99.6 |
| admin3_code | 100.0 |
| admin4_code | 100.0 |
| population | 0.0 |
| elevation | 98.4 |
| dem | 0.0 |
| timezone | 0.0 |
| modification_date | 0.0 |

### Wikipedia parsed: 33 rows, 0 duplicate rows

| column | missing_% |
|---|---|
| wiki_id | 0.0 |
| english_name | 0.0 |
| arabic_name | 0.0 |
| arabic_normalized | 0.0 |
| governorate | 0.0 |
| area_code | 12.1 |
| population_raw | 0.0 |
| population | 0.0 |

### Nominatim candidates: 38 rows, 0 duplicate rows

| column | missing_% |
|---|---|
| wiki_id | 0.0 |
| wiki_name | 0.0 |
| rank | 0.0 |
| osm_type | 0.0 |
| osm_id | 0.0 |
| category | 0.0 |
| type | 0.0 |
| lat | 0.0 |
| lon | 0.0 |
| name_ar | 2.6 |
| name_en | 2.6 |
| display_name | 0.0 |
