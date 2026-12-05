interest = 0.025
h_per_y = 8766
capacity_factor = 0.9
n = 25
isbl = 0
fixed_op = 0

electricity_cost = 0.1201 #$/kwh
natural_gas_cost = 1.19/1e6 #$/KJ
water_cost = 2.65 #$/m3
ammonia_sale_price = 1.359 #$/kg
co2_cost = 100/1000 #$/kg

nat_gas_in = (19.348 + 1888.54) * h_per_y #KJ/y
electricity_in = 79899 * h_per_y #Kwh/y
water_in = (171.17678490246 + 1.8033904734021 + 0.772949142169967) * h_per_y #m3/y
ammonia_production = 56284.8204650726 * h_per_y #kg/y
co2_production = 104443.832498102 * h_per_y #kg/y

def cpr(main_product:float, co_product:float, co_product_price:float) -> float:
    """
    Calculate co-product revenue
    main_product is main product production
    co_product is co-product production
    co_product_price is co-product price
    """
    return (co_product * co_product_price) / main_product

def crf(interest:float,n:int) -> float:
    """
    Calculate Capital Recovery Factor (A/P)
    """
    return (interest * (1 + interest) ** n) / ((1 + interest) ** n - 1)

def lcop(interest:float,n:int,fci:float,fom:float,vom:float,cf:float,S:float,cpr:float) -> float:
    """
    Calculates Levelized Cost of Production
    Interest is interest rate
    n is number of years
    fci is fixed capital investment (ISBL) $
    fom is fixed OPEX $/y
    vom is variable OPEX $/kg
    cf is capacity factor
    S is design capacity
    cpr is co-product revenue $/kg
    """
    return (crf(interest,n) * fci + fom) / (cf * S * h_per_y) + vom - cpr