import temp_tools as tt # import แบบที่ 3 : ตั้งชื่อย่อ

print("=== คัดกรองอุณหภูมิ ===")
reading_f = 100.4
reading_c = tt.to_celsius(reading_f)
print(f"{reading_f} °F = {reading_c} °C")
print(f"มีไข้หรือไม่ : {tt.is_fever(reading_c)}")
print(f"เกณฑ์ไข้ : {tt.FEVER_LIMIT} °C = {tt.to_fahrenheit(tt.FEVER_LIMIT)} °F")