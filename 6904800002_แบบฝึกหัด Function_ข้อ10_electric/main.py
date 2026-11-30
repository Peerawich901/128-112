import electric_tools

records = []
house_no = 1

while True:
    try:
        units = float(input(f"หน่วยไฟฟ้าของบ้านที่ {house_no} (-1 เพื่อจบ): "))
    except ValueError:
        print("กรุณากรอกตัวเลข")
        continue
    if units == -1:
        break
    elif not electric_tools.is_valid_units(units):
        print("จำนวนหน่วยไฟฟ้าที่ถูกต้อง (0 หรือมากกว่า)")
        continue
    else:
        record = electric_tools.make_record(house_no, units)
        records.append(record)
        house_no += 1
        print(f"ยอดชำระ {electric_tools.total_bill(units)} บาท")

summary = electric_tools.summarize(records)
if summary is not None:
    print(f"จำนวนบ้าน : {summary['count']}")
    print(f"ยอดรวม : {summary['total']} บาท")
    print(f"ยอดเฉลี่ย : {summary['average']} บาท")
    print(f"ยอดสูงสุด : {summary['max']} บาท")
else:
    print("ไม่มีข้อมูล")