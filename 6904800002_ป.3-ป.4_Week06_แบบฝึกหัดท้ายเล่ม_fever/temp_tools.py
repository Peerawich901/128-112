# temp_tools : เครื่อรื่งมือมืแปลงหน่วยและตรวจไข้
FEVER_LIMIT = 37.5 # องศาเซลเซียซีส : ตั้งแต่ค่านี้ขึ้นไปถือว่ามีไข้
ABS_ZERO_C = -273.15 # อุณหภูมิต่ําสุดสุดที่เป็นป็นไปได้
ABS_ZERO_F = -459.67
BODY_MIN = 30.0 # ช่วงอุณหภูมิร่างกายที่วัดได้จริง
BODY_MAX = 45.0

def to_celsius(f):
# แปลง องศาฟาเรนไฮต์ เป็น เซลเซียซีส คืน None ถ้าต่ำกว่า ศูนย์สัมบูรณ์ของ F
    if f < ABS_ZERO_F:
        return None
    return round((f - 32) * 5 / 9, 1)

def to_fahrenheit(c):
# แปลง องศาเซลเซียสเป็น ฟาเรนไฮต์ คืน None ถ้าต่ำกว่า ศูนย์สัมบูรณ์ของ C
    if c < ABS_ZERO_C:
        return None
    return round(c * 9 / 5 + 32, 1)

def is_fever(celsius):
# คืน True เมื่อมื่อุณหภูมิร่างกายตั้งแต่ 37.5 ขึ้นไป (ค่าที่วัดผิด ได้ False)
    if celsius < BODY_MIN or celsius > BODY_MAX:
        return False # ด่านคัดกรอง : ค่าที่ร่างกายเป็นไม่ได้
    return celsius >= FEVER_LIMIT

if __name__ == "__main__":
    print("[ทดลองใน temp_tools]")
    print("to_celsius(98.6) :", to_celsius(98.6))
    print("to_fahrenheit(37) :", to_fahrenheit(37))
    print("is_fever(38.2) :", is_fever(38.2))