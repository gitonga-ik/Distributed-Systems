def compound_interest(principal, rate, frequency, time) -> float:
    """
    Docstring for compound_interest
    
    :param principal: Principal amount
    :param rate: Rate of compounding
    :param frequency: Times per year that interest will be compounded
    :param time: Time to consider (expressed in years)
    :rtype: float: Amount after compounding
    """
    return principal * (1 + ((rate/100)/frequency))**(frequency*time)

def simple_interest(principal, rate, time) -> float:
    """
    Docstring for compound_interest
    
    :param principal: Principal amount
    :param rate: Rate of compounding
    :param time: Time to consider (expressed in years)
    :rtype: float: Interest after time frequency
    """
    return (principal * rate * time)/100

def main():
    compound_principal = 10_000
    compound_rate = 3.875
    compound_frequency = 12
    compound_time = 7.5
    print(f"{compound_principal} compounded {compound_frequency} times a year at a rate of {compound_rate}% for {compound_time} years is: {compound_interest(compound_principal, compound_rate, compound_frequency, compound_time)}")

    simple_principal = 100_000
    simple_rate = 10
    simple_time = 2
    print(f"The simple interest gained from investing {simple_principal} at a rate of {simple_rate}% for {simple_time} years is: {simple_interest(simple_principal,simple_rate, simple_time)}")

if __name__ == "__main__":
    main()