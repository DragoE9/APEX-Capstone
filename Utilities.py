def K_table(equation:callable,T_min:float,T_max:float,n:int) -> list[tuple[float]]:
    """
    Generates a table of K values based on a given expression

    Accepts a function K(T) as a callable, and computes the table
    """
    T_values = [T_min + i * (T_max - T_min) / (n - 1) for i in range(n)]
    K_values = [equation(T) for T in T_values]
    return list(zip(T_values, K_values))

def C_to_K(T:float) -> float:
    """
    Converts temperature in celsius to Kelvin
    """
    return T + 273.15

def K_to_C(T:float) -> float:
    """
    Converts temperature in Kelvin to celsius
    """
    return T - 273.15

def table_to_csv(table:list[tuple[float]], filename:str, header:list[str]=None) -> None:
    """
    Saves a table of values to a CSV file

    Accepts a list of tuples and a filename, and writes the data to the file
    """
    import csv
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        if header:
            writer.writerow(header)
        for row in table:
            writer.writerow(row)