import numpy
import matplotlib.pyplot as plotter

# Constants
h_per_y = 8766
capacity_factor = 0.9370
n = 25

base_variables = {
    "interest": 0.05,
    "isbl": 392619440.26,  # $
    "fixed_op": 59669820.25,  # $/y
    "electricity_cost": 0.1201,  # $/kwh
    "natural_gas_cost": 1.19/1e6,  # $
    "water_cost": 2.65,  # $/m3
    "ammonia_sale_price": 1.359  # $/kg
}

ranges = {
    "interest": numpy.linspace(0,1.0,100),
    "isbl": numpy.linspace(-0.2,0.5,100),  # $
    "fixed_op": numpy.linspace(-0.2,1.0,100),  # $/y
    "electricity_cost": numpy.linspace(-0.2,0.2,100),  # $/kwh
    "natural_gas_cost": numpy.linspace(-0.5,1.0,100),  # $/KJ
    "water_cost": numpy.linspace(-0.2,0.2,100),  # $/m3
    "ammonia_sale_price": numpy.linspace(-0.2,0.2,100)  # $/kg
}

co2_cost = 0/1000 #$/kg

nat_gas_in = (1.88856e9 + 1632920.87) * h_per_y #KJ/y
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
    return (crf(interest,n) * fci + fom) / (cf * S) + vom - cpr

def vom(electricity_cost:float,natural_gas_cost:float,water_cost:float) -> float:
    """
    Calculate Variable OPEX $/kg
    electricity_cost is electricity cost $/kwh
    natural_gas_cost is natural gas cost $/KJ
    water_cost is water cost $/m3
    electricity_in is electricity consumption kwh/y
    nat_gas_in is natural gas consumption KJ/y
    water_in is water consumption m3/y
    ammonia_production is ammonia production kg/y
    """
    return (electricity_cost*electricity_in + natural_gas_cost*nat_gas_in + water_cost*water_in)/ammonia_production

print(f"Natural Gas Cost: {base_variables['natural_gas_cost']*nat_gas_in/ammonia_production}")
print(f"Electricity Cost: {base_variables['electricity_cost']*electricity_in/ammonia_production}")
print(f"Water Cost: {base_variables['water_cost']*water_in/ammonia_production}")

fixed_cost_per_unit = base_variables["fixed_op"]/(ammonia_production * capacity_factor)
print(f"Fixed Cost per Unit Production: ${fixed_cost_per_unit:.6f}")

anuity = crf(base_variables["interest"],n) * base_variables["isbl"]
print(f"Annuity: ${anuity:.2f}")
print(f"Annuity per Unit Production: ${anuity/(ammonia_production * capacity_factor):.6f}")

base_lcop = lcop(base_variables["interest"],n,base_variables["isbl"],base_variables["fixed_op"],vom(base_variables["electricity_cost"],base_variables["natural_gas_cost"],base_variables["water_cost"]),capacity_factor,ammonia_production,cpr(ammonia_production,co2_production,co2_cost))
base_profit = base_variables["ammonia_sale_price"] - base_lcop
print(f"Base LCOA: {base_lcop}")
print(f"Base Profit: {base_profit}")
print(f"Estimated Annual Profit: {base_profit * ammonia_production * capacity_factor}")

fig, ax = plotter.subplots()
for key, values in ranges.items():
    x = [base_variables[key] * (1 + v) for v in values]
    if key == "interest":
        y = [base_variables["ammonia_sale_price"] - lcop(i,n,base_variables["isbl"],base_variables["fixed_op"],vom(base_variables["electricity_cost"],base_variables["natural_gas_cost"],base_variables["water_cost"]),capacity_factor,ammonia_production,cpr(ammonia_production,co2_production,co2_cost)) for i in x]
        print(f"Interest Rate Range: {min(y) - max(y)}")
    elif key == "isbl":
        y = [base_variables["ammonia_sale_price"] - lcop(base_variables["interest"],n,i,base_variables["fixed_op"],vom(base_variables["electricity_cost"],base_variables["natural_gas_cost"],base_variables["water_cost"]),capacity_factor,ammonia_production,cpr(ammonia_production,co2_production,co2_cost)) for i in x]
        print(f"ISBL Range: {min(y) - max(y)}")
    elif key == "fixed_op":
        y = [base_variables["ammonia_sale_price"] - lcop(base_variables["interest"],n,base_variables["isbl"],i,vom(base_variables["electricity_cost"],base_variables["natural_gas_cost"],base_variables["water_cost"]),capacity_factor,ammonia_production,cpr(ammonia_production,co2_production,co2_cost)) for i in x]
        print(f"Fixed Operating Cost Range: {min(y) - max(y)}")
    elif key == "electricity_cost":
        y = [base_variables["ammonia_sale_price"] - lcop(base_variables["interest"],n,base_variables["isbl"],base_variables["fixed_op"],vom(i,base_variables["natural_gas_cost"],base_variables["water_cost"]),capacity_factor,ammonia_production,cpr(ammonia_production,co2_production,co2_cost)) for i in x]
        print(f"Electricity Cost Range: {min(y) - max(y)}")
    elif key == "natural_gas_cost":
        y = [base_variables["ammonia_sale_price"] - lcop(base_variables["interest"],n,base_variables["isbl"],base_variables["fixed_op"],vom(base_variables["electricity_cost"],i,base_variables["water_cost"]),capacity_factor,ammonia_production,cpr(ammonia_production,co2_production,co2_cost)) for i in x]
        print(f"Natural Gas Cost Range: {min(y) - max(y)}")
    elif key == "water_cost":
        y = [base_variables["ammonia_sale_price"] - lcop(base_variables["interest"],n,base_variables["isbl"],base_variables["fixed_op"],vom(base_variables["electricity_cost"],base_variables["natural_gas_cost"],i),capacity_factor,ammonia_production,cpr(ammonia_production,co2_production,co2_cost)) for i in x]
        print(f"Water Cost Range: {min(y) - max(y)}")
    elif key == "ammonia_sale_price":
        y = [i - lcop(base_variables["interest"],n,base_variables["isbl"],base_variables["fixed_op"],vom(base_variables["electricity_cost"],base_variables["natural_gas_cost"],base_variables["water_cost"]),capacity_factor,ammonia_production,cpr(ammonia_production,co2_production,co2_cost)) for i in x]
        print(f"Ammonia Sale Price Range: {min(y) - max(y)}")
    ax.plot(values,y,label=key)

ax.set_xlabel("Variable Change (%)")
ax.set_ylabel("Profit per Unit Production ($/kg)")
ax.set_title("Sensitivity Analysis of Per-Unit Profit Margins")
ax.legend()
plotter.show()