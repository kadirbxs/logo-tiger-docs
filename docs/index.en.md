---
hide:
  - navigation
  - toc
---

<div class="form-sheet" markdown>

# Logo Tiger 3 database guide

<p class="lede">The tables, fields and voucher type codes in Logo Tiger 3's SQL Server database. Keep it open while writing reports, building integrations or tracing where a record came from.</p>

<div class="doors">
<a href="fis-turleri/"><strong>Voucher types</strong><span>Every TRCODE, IOCODE, SIGN and MODULENR code on one page</span></a>
<a href="tablolar/"><strong>Tables</strong><span>Fields, types, relations and indexes of every table</span></a>
<a href="kavramlar/adlandirma/"><strong>Table naming</strong><span>What the L_, LG_XXX_ and LG_XXX_YY_ prefixes mean</span></a>
</div>

</div>

## How to read it

- **Table names** are written without the company and period numbers: in `LG_XXX_YY_STLINE`, `XXX` is the three-digit company number and `YY` the two-digit period number (`001` and `01` for company 1, period 1).
- **Voucher type codes** (TRCODE) are numbered separately in each module. Code 8 means wholesale dispatch note on a dispatch and wholesale invoice on an invoice, and the same invoice appears as 38 in the account transactions. All equivalents are in the document chain table on the [Voucher types](fis-turleri.md) page.
- **Relations** are not declared as foreign keys in the database. Fields ending in `...REF` point to the `LOGICALREF` field of the target table.
