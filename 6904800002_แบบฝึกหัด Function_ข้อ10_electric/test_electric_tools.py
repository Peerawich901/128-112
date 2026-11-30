import electric_tools

assert electric_tools.is_valid_units(0) == True
assert electric_tools.is_valid_units(-5) == False
assert electric_tools.energy_charge(0) == 0 
assert electric_tools.energy_charge(150) == 487.5  
assert electric_tools.energy_charge(151) == 491.72
assert electric_tools.energy_charge(400) == 1542.5   
assert electric_tools.energy_charge(401) == 1546.92
assert electric_tools.energy_charge(-5) == None
assert electric_tools.total_bill(0) == 40.9 
assert electric_tools.total_bill(150) == 562.52
assert electric_tools.total_bill(151) == 567.04 
assert electric_tools.total_bill(400) == 1691.37
assert electric_tools.total_bill(401) == 1696.1  
assert electric_tools.total_bill(-5) == None
records = [electric_tools.make_record(1,100),electric_tools.make_record(2,151),electric_tools.make_record(3,500)]
assert electric_tools.summarize(records) == {"count": 3, "total": 3120.0, "average": 1040.0, "max": 2164.31}
assert electric_tools.summarize([]) == None
print("ผ่านทุกกรณีทดสอบ!")