from functools import reduce
import operator

def tuple_product(numbers):
    """
    Calculate the product of all numbers in a tuple.
    :param numbers: tuple of integers or floats
    :return: product of all elements
    """
    # Validate input type
    if not isinstance(numbers, tuple):
        raise TypeError("Input must be a tuple.")
    if not numbers:  # Empty tuple case
        return None
    for num in numbers:
        if not isinstance(num, (int, float)):
            raise ValueError("All elements in the tuple must be numbers.")

    # Calculate product using reduce and operator.mul
    return reduce(operator.mul, numbers, 1)