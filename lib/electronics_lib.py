# electronics_lib.py

class ResistorCalc:
    def __init__(self):
        # ข้อมูลรหัสสีและตัวย่อ
        # BK=Black, BN=Brown, RD=Red, OR=Orange, YW=Yellow, GN=Green
        # BL=Blue, VT=Violet, GY=Grey, WH=White, GD=Gold, SL=Silver
        self.color_map = {
            'BK': {'val': 0, 'mul': 1,          'name': 'Black'},
            'BN': {'val': 1, 'mul': 10,         'name': 'Brown'},
            'RD': {'val': 2, 'mul': 100,        'name': 'Red'},
            'OR': {'val': 3, 'mul': 1000,       'name': 'Orange'},
            'YW': {'val': 4, 'mul': 10000,      'name': 'Yellow'},
            'GN': {'val': 5, 'mul': 100000,     'name': 'Green'},
            'BL': {'val': 6, 'mul': 1000000,    'name': 'Blue'},
            'VT': {'val': 7, 'mul': 10000000,   'name': 'Violet'},
            'GY': {'val': 8, 'mul': 1,          'name': 'Grey'},
            'WH': {'val': 9, 'mul': 1,          'name': 'White'},
            'GD': {'val': 0, 'mul': 0.1,        'name': 'Gold'},
            'SL': {'val': 0, 'mul': 0.01,       'name': 'Silver'}
        }

    def smd_to_ohm(self, code: str):
        """คำนวณ SMD Code (เช่น '102', '4R7')"""
        code = code.upper()
        if 'R' in code:
            return float(code.replace('R', '.'))
        try:
            val = int(code[:-1])
            mul = int(code[-1])
            return val * (10 ** mul)
        except:
            return "Error: Invalid SMD code"

    def color_to_ohm(self, band_list: list):
        """คำนวณรหัสสีจาก List ตัวย่อ (เช่น ['BN', 'BK', 'RD'])"""
        try:
            d1 = self.color_map[band_list[0]]['val']
            d2 = self.color_map[band_list[1]]['val']
            mul = self.color_map[band_list[2]]['mul']
            return (d1 * 10 + d2) * mul
        except KeyError:
            return "Error: Invalid color abbreviation"

    def get_color_info(self):
        """คืนค่าตารางตัวย่อสี"""
        return {k: v['name'] for k, v in self.color_map.items()}

class PowerLib:
    """กฎของโอห์มและสูตรไฟฟ้าพื้นฐาน"""
    # V = Voltage (แรงดัน), I = Current (กระแส), R = Resistance (ความต้านทาน), P = Power (กำลังไฟ)

    @staticmethod
    def ohms_law(V=None, I=None, R=None):
        if V is None: return I * R  # หา V
        if I is None: return V / R  # หา I
        if R is None: return V / I  # หา R
        return None

    @staticmethod
    def power_calc(P=None, V=None, I=None, R=None):
        if P is None:
            if V and I: return V * I
            if I and R: return (I**2) * R
            if V and R: return (V**2) / R
        return P

    @staticmethod
    def combine_resistors(r_list: list, mode='series'):
        if mode == 'series':
            return sum(r_list)
        elif mode == 'parallel':
            return 1 / sum(1/r for r in r_list)

    @staticmethod
    def led_resistor(v_source, v_led, i_led_ma):
        """คำนวณ R สำหรับ LED (i_led_ma คือกระแสในหน่วย mA)"""
        i_amp = i_led_ma / 1000
        r_needed = (v_source - v_led) / i_amp
        p_watt = (v_source - v_led) * i_amp
        return r_needed, p_watt


def format_ohm(value):
    """แปลงค่า Ohm เป็นหน่วยที่อ่านง่าย (k, M, G)"""
    if not isinstance(value, (int, float)):
        return value
    
    units = ["Ω", "kΩ", "MΩ", "GΩ"]
    unit_index = 0
    
    # วนลูปหาร 1000 เพื่อขยับหน่วย
    while value >= 1000 and unit_index < len(units) - 1:
        value /= 1000.0
        unit_index += 1
    
    # ถ้าเป็นเลขลงตัวให้แสดงจำนวนเต็ม ถ้าไม่ลงตัวให้แสดงทศนิยม 2 ตำแหน่ง
    if value == int(value):
        return f"{int(value)} {units[unit_index]}"
    else:
        return f"{value:.2f} {units[unit_index]}"