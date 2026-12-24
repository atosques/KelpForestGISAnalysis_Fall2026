"""
When labeling the point on the map with the ocean pH, the output can be quite long just like the 
purple urchin output was. Essentially, this program will do the same thing and contain the label
to be at most three decimal points long instead of the entire value of the cell.
To do so, I have to go into the expression editor and set the language to Python and then put in 
this Python script into the editor. Since we are labeling, this requires a return value.
"""

def FindLabel([RASTERVALU]):
    if [RASTERVALU] is not None:
        return "{:,.3f}".format(float([RASTERVALU]))
    return ""
