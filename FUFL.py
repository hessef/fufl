# =============================================================================
# A library of various useful functions that I use frequently
#
# =============================================================================

from Enums import debug_level as Debug
import json
import re

def FindMinDiff(data):
    """
    This function takes an array and finds the minimum difference between adjactent values
    :param data: data to analyze
    :type data: list of number
    :return: minimum difference between adjacent values
    :rtype: float
    """

    current_min = data[1]-data[0]
    for i in range(len(data)-1):
        current_min = min(current_min, data[i+1]-data[i])

    return current_min

def FindMaxDiff(data):
    """
    This function takes an array and finds the maximum difference between adjactent values
    :param data: data to analyze
    :type data: list of number
    :return: maximum difference between adjacent values
    :rtype: float
    """

    current_max = data[1]-data[0]
    for i in range(len(data)-1):
        current_max = max(current_max, data[i+1]-data[i])

    return current_max

def FindAvgDiff(data):
    """
    This function takes an array and finds the average difference between adjactent values
    :param data: data to analyze
    :type data: list of number
    :return: average difference between adjacent values
    :rtype: float
    """

    total_diff = 0
    for i in range(len(data)-1):    #sum up all differences
        total_diff += (data[i+1]-data[i])
    output = total_diff/(len(data)-1)   #divide sum difference by number of differences

    return output

def FindDecimals(value, debug=Debug.NONE):
     """
     This function takes an input and finds the number of decimals it is precise to

     :param value: number to check
     :param debug: debug level

     :type value: int, float
     :type debug: debug_level enum

     :return: number of decimals of precision
     :rtype: int
     """

     if debug == Debug.VERBOSE:
               print("=====RECEIVED VALUE=====")
               print(value)

     if value == int:
          if debug != Debug.NONE:
               print("Received value was an integer")
          output = 1
     else:
          int_base = int(value)
          int_base_str = str(int_base)
          base_str = str(value)
          output = len(base_str) - len(int_base_str) - 1

          if debug != Debug.NONE:
               print("Received value was a float")
               if debug == Debug.VERBOSE:
                    print("=====TRUNCATED VALUE=====")
                    print(int_base)
               print("=====NUMBER OF DECIMAL PLACES=====")
               print(output)
     
     return int(output)

def RoundToBase(value, base=0.01, debug=Debug.NONE):
     """
     This function takes a number and rounds it to a specified base with a precision equal to the
     precision of the given base
     
     :param value: the value to round
     :param base: the base of the value being rounded to
     :param debug: debug level

     :type value: int, float
     :type base: int, float
     :type debug: debug_level enum

     :return: rounded value
     :rtype: int, float; matches the type of the input base
     """

     if debug != Debug.NONE:
          print(f"Received value, base: {value}, {base}")

     ratio = float(value / base)
     rounded = round(ratio)
     precision = FindDecimals(base, debug)
     output = round((rounded * base), precision)

     if debug != Debug.NONE:
          print(f"Calculated value: {output}")
          if debug == Debug.VERBOSE:
               print(f"Ratio: {ratio}\nRounded: {rounded}")
     
     return output

#==========THE FOLLOWING CODE WAS COPIED FROM u/ilkin_huseynzade ON REDDIT.COM WITH DEBUG OUTPUT ADDED BY ME==========
def repl_func(match):
    """
    This function aids PrettyJson in joining lists to a single line
    """
    return " ".join(match.group().split())

def PrettyJson(json_data, output_filepath, indent=4, debug=Debug.NONE):
    """
    This function takes json data and writes it to a file in an easy to read format

    :param json_data: data to write to disk
    :param output_filepath: full filepath of the json file
    :param indent: indent level
    :param debug: debug level

    :type json_data: dict
    :type output_filepath: string
    :type indent: int
    :type debug: debug_level enum

    :return: true if successful, false otherwise
    :rtype: bool
    """
    try:
        with open(output_filepath, "w") as json_file:
                #create base json string
                json_string = json.dumps(json_data, indent=indent)

                if debug == Debug.VERBOSE:
                     print("=====BASE JSON STRING=====")
                     print(json_string)
                elif debug == Debug.INFO:
                     print("CREATED BASE JSON STRING")
                #apply regex to make sure lists stay on the same line
                output = re.sub(r"(?<=\[)[^\[\]]+(?=\])", repl_func, json_string)

                if debug == Debug.VERBOSE:
                     print("=====FORMATTED JSON STRING=====")
                     print(output)
                elif debug == Debug.INFO:
                     print("REFORMATTED JSON STRING")

                #write to disk
                json_file.write(output)

                if debug != Debug.NONE:
                     print("JSON FILE WRITTEN TO DISK")

        return True
    except:
        return False
    
#==========END CODE COPIED FROM REDDIT==========

def clamp(value, min_value, max_value):
    """
    This function clamps a number between a min and max

    :param value: the value to clamp
    :param min_value: the minimum value to output
    :param max_value: the maximum value to output

    :type value: any number (int, float, etc.)
    :type min_value: any number (int, float, etc.)
    :type max_value: any number (int, float, etc.)

    :return: clamped number
    :rtype: any number (int, float, etc.)
    """
    return max(min_value, min(value, max_value))