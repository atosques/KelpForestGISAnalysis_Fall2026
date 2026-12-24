"""
YEAR + MONTH
When calculating the fields of the new YearMonth field, we will be converting a DateTime 
format into a number and decimal format with whole number being the year and decimals 
being the month (e.g. Jan = .00, Nov = .83, Dec = .92). Put this script into the code block.

To call this function, insert this into the "YearMonth =" input: calc_dec_year(!sample_date!)
Click "Okay" to execute the calculation.
"""
from datetime import datetime

def calc_dec_year(date_str):
    if not date_str:
        return None
    
    # Handles both M/D/YYYY (e.g., 11/3/2013) and YYYY-MM-DD (e.g., 2013-11-03)
    for fmt in ("%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(str(date_str).strip(), fmt)
            # Converts month to even decimal increments (Jan = .00, Nov = .83, Dec = .92)
            return round(dt.year + (dt.month - 1) / 12.0, 2)
        except ValueError:
            continue
    return None

"""
YEAR
When calculating the year in a separate field, we will be convering a DateTime
format into a number. We can modify the code above to omit adding decimals that
represent the months.

To call this function, insert this into the "Yr =" input: calc_dec_year(!sample_date!)
Click "Okay" to execute the calculation.
"""

from datetime import datetime

def calc_year(date_str):
    if not date_str:
        return None
    # Handles M/D/YYYY, D/M/YYYY, and YYYY-MM-DD
    for fmt in ("%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(str(date_str).strip(), fmt)
            return dt.year
        except ValueError:
            continue
    return None
