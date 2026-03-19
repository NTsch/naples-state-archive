
"""
Split a multi-sheet Excel workbook into individual Excel 97-2003 (.xls) files.
Usage: python split_sheets.py <input_file>
"""
 
import sys
from pathlib import Path
import pandas as pd
import xlwt
 
def split_sheets(input_path: str):
    src = Path(input_path)
    sheets = pd.read_excel(src, sheet_name=None, header=None)
 
    for sheet_name, df in sheets.items():
        safe_name = "".join(c if c.isalnum() or c in " _-" else "_" for c in sheet_name)
        out_path = src.parent / f"individual_sheets/{src.stem}__{safe_name}.xls"
 
        wb = xlwt.Workbook()
        ws = wb.add_sheet(sheet_name[:31])  # sheet names capped at 31 chars in XLS
        for r, row in enumerate(df.itertuples(index=False)):
            for c, val in enumerate(row):
                if pd.notna(val):
                    ws.write(r, c, val)
        wb.save(str(out_path))
        print(f"  Written: {out_path.name}")
 
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python split_sheets.py <input_file.xls|xlsx>")
        sys.exit(1)
    split_sheets(sys.argv[1])
    print("Done.")
