def calculate_commission(car, employee):
    """
    Calculate complete commission breakdown for a car sale.
    
    Args:
        car: Car object
        employee: EmployeeUser object
        
    Returns:
        dict: Complete commission breakdown with all calculations
    """

    # Use provided sale_price or car's sale_price
    sale_price = float(car.sale_price)
    cost_price = float(car.cost_price)
    
    # Get employee's tax and 401k rates
    tax_rate = float(employee.tax_withholding)  
    k401_rate = float(employee.k401_contribution) 
    
    # Calculate gross profit
    gross_profit = sale_price - cost_price
    
    # Calculate gross commission (25% of gross profit)
    commission_rate = 0.25
    gross_commission = gross_profit * commission_rate
    
    # Calculate deductions
    tax_deduction = gross_commission * (tax_rate / 100)
    k401_deduction = gross_commission * (k401_rate / 100)
    total_deductions = tax_deduction + k401_deduction
    
    # Calculate net commission (take-home)
    net_commission = gross_commission - total_deductions
    
    return {
        'cost_price': cost_price,
        'sale_price': sale_price,
        'gross_profit': gross_profit,
        'commission_rate': commission_rate * 100,  # as percentage
        'gross_commission': gross_commission,
        'tax_rate': tax_rate,
        'tax_deduction': tax_deduction,
        'k401_rate': k401_rate,
        'k401_deduction': k401_deduction,
        'total_deductions': total_deductions,
        'net_commission': net_commission,
    }