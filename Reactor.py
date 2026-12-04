import Utilities as UT
import numpy

R = 8.31446261815324 # J/mol/K

def K_WGS(T:float) -> float:
    """
    WGS Keq correlation. T in K
    """
    K = numpy.exp(5693*T**-1+1.077*numpy.log(T)+5.44e-4*T-1.125*10**-7*T**2-49170*T**-2-13.148)
    return K

def K_SMR(T:float) -> float:
    """
    SMR Keq correlation. T in K
    """
    K = numpy.exp(-757.323*10**5*T**-3+997.315*10**3*T**-2-28.893*10**3*T**-1+31.29)
    return K

def K_Ammonia(T:float) -> float:
    """
    Ammonia Keq correlation. T in K
    """
    K = 1.3628e-6*numpy.exp(-1*(-5.1111e4/(R*T)))
    return K

if __name__ == "__main__":
    T_min = UT.C_to_K(300)
    T_max = UT.C_to_K(500)
    n = 11
    K_table = UT.K_table(K_WGS, T_min, T_max, n)
    UT.table_to_csv(K_table, "K_WGS.csv", header=["Temperature (K)", "K value"])
    K_table = UT.K_table(K_SMR, T_min, T_max, n)
    UT.table_to_csv(K_table, "K_SMR.csv", header=["Temperature (K)", "K value"])
    K_table = UT.K_table(K_Ammonia, T_min, T_max, n)
    UT.table_to_csv(K_table, "K_Ammonia.csv", header=["Temperature (K)", "K value"])