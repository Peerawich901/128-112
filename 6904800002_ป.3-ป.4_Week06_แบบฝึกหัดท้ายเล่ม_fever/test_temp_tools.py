from temp_tools import to_celsius, to_fahrenheit, is_fever # import แบบที่ 3 : ตั้งชื่อย่อ

def test_to_celsius():
# ทดสอบ to_celsius : ปกติ ขอบ และค่าผิด
    assert to_celsius(212) == 100.0, "212°F คือจุดเดือด" # ปกติ
    assert to_celsius(98.6) == 37.0, "98.6°F คืออุณหภูมิภู ร่มิาร่ งกาย" # ปกติ
    assert to_celsius(32) == 0.0, "32°F คือจุดเยือยืกแข็ง" # ขอบ
    assert to_celsius(-459.67) is not None, "ศูนย์สัย์ มสั บูรณ์พอดียังยั แปลงได้" # ขอบล่าง
    assert to_celsius(-500) is None, "ต่ํา กว่าว่ ศูนย์สัย์ มสั บูรณ์ต้ณ์ ต้องได้ None" # ผิด
    print(" test_to_celsius : ผ่านทั้ง 5 กรณี" )
    return 5

def test_to_fahrenheit():
# ทดสอบ to_fahrenheit : ปกติ ขอบ และค่าผิด
    assert to_fahrenheit(100) == 212.0, "100°C คือจุดเดือด" # ปกติ
    assert to_fahrenheit(37) == 98.6, "37°C คืออุณหภูมิร่างกาย" # ปกติ
    assert to_fahrenheit(0) == 32.0, "0°C คือจุดเยือกแข็ง " # ขอบ
    assert to_fahrenheit(-40) == -40.0, "-40 คือจุดที่สองหน่วยเท่ากัน" # ขอบ
    assert to_fahrenheit(-300) is None, "ต่ำกว่า ศูนย์สัมบูรณ์ ต้องได้ None" # ผิด
    print("test_to_fahrenheit : ผ่านทั้ง 5 กรณี")
    return 5

def test_is_fever():
  # ทดสอบ is_fever : ปกติ ขอบสองข้างของ 37.5 และค่าผิด
    assert is_fever(36.5) is False, "36.5 ปกติ ไม่มีม่ ไมีข้" # ปกติ
    assert is_fever(39.0) is True, "39.0 มีไมีข้" # ปกติ
    assert is_fever(37.5) is True, "37.5 คือขอบล่างของไข้" # ขอบบนเส้น
    assert is_fever(37.4) is False, "37.4 ต้องยังไม่เป็นไข้" # ขอบใต้เส้น
    assert is_fever(-5) is False, "ค่าติดลบคือวัดผิด " # ผิด
    assert is_fever(98.6) is False, "ใส่ °F แทน °C ต้องไม่นับเป็นไข้" # ผิด
    print("test_is_fever : ผ่านทั้ง 6 กรณี")
    return 6

def run_all_tests():
# เรียกทุกชุดทดสอบ แล้วคืนจํานวนกรณีที่ผ่านทั้งหมด
    passed = 0
    passed = passed + test_to_celsius()
    passed = passed + test_to_fahrenheit()
    passed = passed + test_is_fever()
    return passed

if __name__ == "__main__":
    print("=== ทดสอบ temp_tools ===")
    total = run_all_tests()
    print(f"ผ่านทั้งหมด {total} กรณี")