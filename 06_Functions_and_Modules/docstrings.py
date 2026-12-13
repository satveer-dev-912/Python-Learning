#Docstrings are basically the comments written inside the functionsto explain the function or to provide information about that function. 

def sum(a,b):
    """Returns the sum of two numbers
    Parameters:
    
    a(int):The first number.
    b(int):The second number.
    
    Returns:
    int:The sum of two numners.
    """
    return a+b
print(sum.__doc__) 
#Accessed using the [funtction_name.(__doc__)] attribute