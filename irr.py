def npv(rate, cash_flows):
    """
    Calculate Net Present Value (NPV)
    rate is interest rate
    cash_flows is list of cash flows for each year
    """
    return sum(cf / (1 + rate) ** y for y, cf in enumerate(cash_flows))

def irr(cash_flows, guess=0.1, tol=1e-6, max_iter=100):
    """
    Calculate Internal Rate of Return (IRR)
    cash_flows is list of cash flows for each year
    guess is initial guess for IRR
    tol is tolerance for convergence
    max_iter is maximum number of iterations
    """
    rate = guess
    for _ in range(max_iter):
        npv_value = npv(rate, cash_flows)
        if abs(npv_value) < tol:
            return rate
        # Calculate derivative of NPV with respect to rate
        d_npv = sum(-y * cf / (1 + rate) ** (y + 1) for y, cf in enumerate(cash_flows))
        if d_npv == 0:
            break  # Avoid division by zero
        rate -= npv_value / d_npv
    raise ValueError("IRR did not converge")

if __name__ == "__main__":
    cash_flows = [439675393]*25
    cash_flows[0] = -392619440.26
    print(f"Cash Flows: {cash_flows}")
    result = irr(cash_flows)
    print(f"Calculated IRR: {result:.6f}")