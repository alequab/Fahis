# Fault code and standard value data

## dtc_generic.json and dtc_details.json.gz

Titles, descriptions, common causes, symptoms and flags for generic fault codes, built from [OBDex](https://github.com/foerbsnavi/OBDex). Only the English text is kept.

- **Licence:** CC0 1.0, a public-domain dedication, full text in [LICENSE-OBDex](LICENSE-OBDex)
- **Covers:** generic codes only (P0, P2, P3, B0, C0, U0 and U3)
- **Doesn't cover:** manufacturer-specific codes, whose meaning depends on the carmaker

OBDex is reviewing its codes one by one, so check important diagnoses against a service manual.

## dtc_details_ar.json

Arabic for the common causes and symptoms in `dtc_details.json.gz`, translated for Fahis. Each English text is the key to its Arabic one, so a text shared by many codes is translated once.

- **Source:** the English text of OBDex, under the same CC0 1.0 dedication
- **Covers:** 576 texts, enough for the causes and symptoms of 1,564 codes. A code with any text missing is shown in English.

## dtc_oem.json

Names of manufacturer-specific fault codes, grouped by make. Fahis uses the list for the connected car's make.

- **Source:** [Wal33D/dtc-database](https://github.com/Wal33D/dtc-database)
- **Licence:** MIT, full text in [LICENSE-dtc-database](LICENSE-dtc-database)
- **Covers:** 32 makes, in English

## repair_plans.json and repair_plans_ar.json

Repair steps for 90 fault codes, with a difficulty, US parts costs and labor hours. The second file holds the Arabic translation of the text.

- **Source:** the free sample of [MechanicDB](https://github.com/MechanicDB/MechanicDB-public), with a few plans added for Fahis
- **Licence:** ODbL 1.0. The changes made and the terms are in [LICENSE-MechanicDB](LICENSE-MechanicDB)

The costs and hours are estimates, and the steps don't replace a service manual.

## standard-pids.json

Definitions of standard OBD-II live values, used only for values Fahis has no tested decoder of its own for.

- **Source:** [OBDb/SAEJ1979](https://github.com/OBDb/SAEJ1979), `signalsets/v3/default.json`, commit `06690177d2d5e11dbf82566297128d673b5a03a7`
- **Authors:** OBDb editors and contributors
- **Licence:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), full text in [../profiles/LICENSE](../profiles/LICENSE)
- **Changes:** the JSON was saved unchanged
