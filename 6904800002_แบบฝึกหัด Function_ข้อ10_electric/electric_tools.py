ELEC_FEE_01 = 3.25 
ELEC_FEE_02 = 4.22
ELEC_FEE_03 = 4.42
END_1 = 150
END_2 = 400
SERVICE = 38.22
VAT = 1.07

def is_valid_units(units):
  if units >= 0:
    return True
  else:
    return False

def energy_charge(units):
  if is_valid_units(units):
    if units <= END_1:
      return round(ELEC_FEE_01 * units, 2)
    elif units <= END_2:
      return round((ELEC_FEE_01 * END_1) + (ELEC_FEE_02 * (units - END_1)), 2)
    else:
      return round((ELEC_FEE_01 * END_1) + (ELEC_FEE_02 * (END_2 - END_1)) + (ELEC_FEE_03 * (units - END_2)), 2)
  else:
    return None

def total_bill(units):
  if is_valid_units(units):
    total = round((energy_charge(units) + SERVICE)*VAT, 2)
    return total
  else:
    return None

def make_record(house_no, units):
  return {"house": (house_no), "units": units, "total": total_bill(units)}

def summarize(records):
  if records == []:
    return None
  else:
    highest = 0
    total = 0
    count = len(records)
    for r in records:
      total = total + r.get('total')
      if r.get('total') > highest:
        highest = r.get('total')
    average = round(total/count, 2)
    return {"count": (count), "total": round((total),2), "average": (average), "max": round((highest),2)}

if __name__ == "__main__":
  print(is_valid_units(0))
  print(is_valid_units(-5))
  print(is_valid_units(151))
  print(energy_charge(100))
  print(energy_charge(250))
  print(energy_charge(500))
  print(total_bill(100))
  print(total_bill(250))
  print(total_bill(500))