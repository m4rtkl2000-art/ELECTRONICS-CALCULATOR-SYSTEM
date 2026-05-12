# main.py
import os
from lib.electronics_lib import ResistorCalc, PowerLib, format_ohm

history = []

def clear_screen():
    """ล้างหน้าจอเพื่อให้ดูสะอาดตา (ใช้ได้ทั้ง Windows/Mac/Linux)"""
    os.system('cls' if os.name == 'nt' else 'clear')
    
def get_float_input(prompt):
    """ฟังก์ชันช่วยรับค่าเลขทศนิยม ถ้าใส่ไม่ใช่เลขจะให้ใส่ใหม่"""
    while True:
        user_input = input(prompt).strip()
        if user_input == "q" or "Q": # กรณีต้องการเว้นว่างเพื่อหาค่านั้นๆ
            return "q"
        if user_input == "": # กรณีต้องการเว้นว่างเพื่อหาค่านั้นๆ
            return None
        try:
            return float(user_input)
        except ValueError:
            print("!! Error: Please input number only or leave it blank.)")

def show_header(title):
    print(f"\n{'='*40}")
    print(f"{title:^40}")
    print(f"{'='*40}")

def main():
    res = ResistorCalc()
    pwr = PowerLib()

    while True:
        show_header("ELECTRONICS CALCULATOR SYSTEM")
        print(" 1. SMD Code Calculation (e.g. 101, 4R7)")
        print(" 2. Resistor Color Band (3-Band)")
        print(" 3. Ohm's Law (Find V, I, or R)")
        print(" 4. Power Law (Find P, V, I, or R)")
        print(" 5. Resistor Combination (Series/Parallel)")
        print(" 6. LED Resistor Calculator")
        print(" 0. Exit Program")
        print(" >> Input Q to return to Main menu <<")
        print("-" * 40)
        
        choice = input("Select Menu (0-6): ")

        if choice == '1':
            while True:
                show_header("SMD CALCULATOR")
                code = input("Enter SMD Code: ")
                result = res.smd_to_ohm(code)
                
                if code == "q":
                    history.clear()
                    break
                
                print(f">> Result: {format_ohm(result)}")
                history.append(format_ohm(result))
                print(f"History: {history}")
                

        elif choice == '2':
            while True:
                show_header("COLOR BAND CALCULATOR")
                info = str(res.get_color_info()).replace("'", "").replace(","," | ")
                print("Abbreviations:", info)
                print("-" * 40)
                bands = input("Enter 3 bands (e.g. BN BK RD): ").upper().split()
                
                if bands == ["Q"] or bands == ["q"]:
                    history.clear()
                    break
                
                if len(bands) == 3:
                    result = res.color_to_ohm(bands)
                    print(f">> Result: {format_ohm(result)}")
                    history.append(format_ohm(result))
                    print(f"History: {history}")
                else:
                    print("!! Error: Please enter exactly 3 colors.")
                    

        elif choice == '3':
            while True:
                show_header("OHM'S LAW")
                print("(V = I * R | R = V / I) | I = V / R")
                print("(Leave blank for the value you want to FIND)")
                v = get_float_input("Voltage (V): ")
                i = get_float_input("Current (I): ")
                r = get_float_input("Resistance (R): ")

                if v or i or r == "q" or v or i or r == "Q":
                    history.clear()
                    break
                else:
                    try:
                        ans = pwr.ohms_law(V=v, I=i, R=r)
                        power = pwr.power_calc(V=v, I=i, R=r)
                        # เช็คว่าถ้าค่าที่คำนวณได้เป็นความต้านทาน (R) ให้ใส่หน่วย k, M
                        if r is None:
                            print(f">> Result (R): {format_ohm(ans)} | POWER LAW: {power:.4f}W")
                            result = f"{format_ohm(ans)}, {power:.4f}W"
                            history.append(result)
                            print(history)
                        elif v is None:
                            print(f">> Result (V): {ans:.4f}  | POWER LAW: {power:.4f}W")
                            result = f"{ans:.4f}, {power:.4f}W"
                            history.append(result)
                            print(history)
                        elif i is None:
                            print(f">> Result (I): {ans:.4f}  | POWER LAW: {power:.4f}W")
                            result = f"{ans:.4f} + {power:.4f}W"
                            history.append(result)
                            print(history)
                        else:
                            print("Your input value is incorrect")
                    except ZeroDivisionError:
                        print("!! Error: Division by zero")                    

        elif choice == '4':
            while True:
                show_header("POWER LAW")
                print("(P = V * I | P = I² × R | P = V² / R)")
                print("(Leave blank for the value you want to FIND)")
                p = get_float_input("Power (P): ")
                v = get_float_input("Voltage (V): ")
                i = get_float_input("Current (I): ")
                r = get_float_input("Resistance (R): ")
                
                if p or v or i or r == "q":
                    history.clear()
                    break
                else:    
                    try:
                        ans = pwr.power_calc(P=p, V=v, I=i, R=r)
                        if r is None and p and v and i:
                            print(f">> Result (R): {format_ohm(ans)}")
                            history.append(format_ohm(ans))
                            print(history)
                        elif v and i:
                            print(f"POWER LAW: {ans:.4f}W")
                            history.append(f"{ans:.4f}W")
                            print(history)
                        elif i and r:
                            print(f"POWER LAW: {ans:.4f}W")
                            history.append(f"{ans:.4f}W")
                            print(history)
                        elif v and r:
                            print(f"POWER LAW: {ans:.4f}W")
                            history.append(f"{ans:.4f}W")
                            print(history)
                        else:
                            print("Your input value is incorrect")
                    except ZeroDivisionError:
                        print("!! Error: Division by zero")
                
                

        elif choice == '5':
            while True:
                show_header("RESISTOR COMBINATION")
                mode = input("Select Mode (S=Series / P=Parallel): ").lower()
                
                
                if mode == 'q' or 'q':
                    break
                else:
                    r_input = input("Enter R values separated by space: ").split()
                    r_list = [float(x) for x in r_input]
                    
                    if mode == 's':
                        ans = pwr.combine_resistors(r_list, mode='series')
                        history.append(ans)
                        print(history)
                    elif mode == 'p':
                        ans = pwr.combine_resistors(r_list, mode='parallel')
                        history.append(ans)
                        print(history)
                    else:
                        print("You input the wrong mode")
                        
                    print(f">> Total Resistance: {ans:.4} Ω")
                
                

        elif choice == '6':
            while True:
                show_header("LED RESISTOR CALCULATOR")
                vs = float(input("Source Voltage (V): "))
                vl = float(input("LED Forward Voltage (V): "))
                il = float(input("LED Current (mA): "))
                r_val, p_watt = pwr.led_resistor(vs, vl, il)
                print(f">> Required R: {r_val} Ω")
                print(f">> Power Dissipation: {p_watt:.4f} W")
                
                history.append(f"{r_val} Ω, {p_watt:.4f} W")
                if vs or vl or il == "q":
                    break

        elif choice == '0':
            print("Exit Program... Goodbye!")
            break

        #clear_screen()

if __name__ == "__main__":
    main()
