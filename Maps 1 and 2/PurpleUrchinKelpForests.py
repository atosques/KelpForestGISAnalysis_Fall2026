"""
When labeling the point on the map with the purple urchin density mean, the output is quite long. 
I would like to shrink the output to contain at most three decimal points instead of the entire output.
To do so, I have to go into the expression editor and set the language to Python and then put in 
this Python script into the editor. Since we are labeling, this requires a return value.
"""
def FindLabel([Purple_UrchinDensity_m2_mean]):
    if [Purple_UrchinDensity_m2_mean] is not None:
        return "{:,.3f}".format(float([Purple_UrchinDensity_m2_mean]))
    return ""
