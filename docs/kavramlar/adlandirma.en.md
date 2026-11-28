# Table Naming

| Prefix | Scope | Example | Description |
|---|---|---|---|
| `L_` | System | `L_CAPIFIRM` | System tables shared by all firms: firm and period definitions, users, parameters. |
| `LG_XXX_` | Firm | `LG_XXX_ITEMS`, `LG_XXX_CLCARD` | Card tables. `XXX` is the three-digit firm number. Cards are independent of the period. |
| `LG_XXX_YY_` | Period | `LG_XXX_YY_STFICHE`, `LG_XXX_YY_STLINE` | Transaction and voucher tables. `YY` is the two-digit period number. Each period has its own set of tables. |
| `LV_XXX_` / `LV_XXX_YY_` | View | — | Views created by Logo. |

## Header and line structure

Vouchers consist of a **header** table and a **line** table. Examples:

- `STFICHE` (item voucher header) → `STLINE` (item transactions)
- `CLFICHE` → `CLFLINE`
- `EMFICHE` → `EMFLINE`
- `BNFICHE` → `BNFLINE`

## LOGICALREF and `*REF` fields

- Every table's primary key is the `LOGICALREF` field (int).
- Fields whose names end in `REF` usually point to another table's `LOGICALREF`. For example, `STLINE.STOCKREF` → `ITEMS.LOGICALREF`.
- None of these relations are defined as foreign keys in SQL Server. The **Relations** section on each table page shows the targets.
