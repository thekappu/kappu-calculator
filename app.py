import math
from flask import Flask, jsonify, render_template, request
app = Flask(__name__)
# Mapping of operations by dictionary dispatch
OPS = {
    # Arithmetic
    'add': lambda a, b: a + b,
    'sub': lambda a, b: a - b,
    'mul': lambda a, b: a * b,
    'div': lambda a, b: 'Error: Div by 0' if b == 0 else round(a / b, 4),
    'mod': lambda a, b: 'Error: Div by 0' if b == 0 else a % b,
    'pow': lambda a, b: a ** b,

    # Logical
    'and': lambda a, b: int(bool(a) and bool(b)),
    'or': lambda a, b: int(bool(a) or bool(b)),
    'not': lambda a, b: int(not bool(a)),
    'xor': lambda a, b: int(bool(a) ^ bool(b)),

    # Bitwise
    'band': lambda a, b: int(a) & int(b),
    'bor': lambda a, b: int(a) | int(b),
    'bxor': lambda a, b: int(a) ^ int(b),
    'bnot': lambda a, b: ~int(a),
    'lshift': lambda a, b: int(a) << int(b),
    'rshift': lambda a, b: int(a) >> int(b),

    # Mensuration - 2D Shapes
    'circle_area': lambda r, _: round(math.pi * r**2, 4),
    'circle_perim': lambda r, _: round(2 * math.pi * r, 4),
    'rect_area': lambda l, w: round(l * w, 4),
    'rect_perim': lambda l, w: round(2 * (l + w), 4),
    'sq_area': lambda s, _: round(s**2, 4),
    'sq_perim': lambda s, _: round(4 * s, 4),
    'tri_area': lambda b, h: round(0.5 * b * h, 4),
    'tri_perim': lambda a, _: round(3 * a, 4),

    # Mensuration - 3D Shapes
    'cube_vol': lambda s, _: round(s**3, 4),
    'cube_tsa': lambda s, _: round(6 * s**2, 4),
    'cube_csa': lambda s, _: round(4 * s**2, 4),
    'cyl_vol': lambda r, h: round(math.pi * r**2 * h, 4),
    'cyl_tsa': lambda r, h: round(2 * math.pi * r * (r + h), 4),
    'cyl_csa': lambda r, h: round(2 * math.pi * r * h, 4),
    'sphere_vol': lambda r, _: round((4/3) * math.pi * r**3, 4),
    'sphere_tsa': lambda r, _: round(4 * math.pi * r**2, 4),
    'cone_vol': lambda r, h: round((1/3) * math.pi * r**2 * h, 4),
    'cone_tsa': lambda r, h: round(math.pi * r * (r + math.hypot(r, h)), 4),
    'cone_csa': lambda r, h: round(math.pi * r * math.hypot(r, h), 4),

    # Number System Conversions
    'dec_bin': lambda a, _: bin(int(a))[2:],
    'dec_oct': lambda a, _: oct(int(a))[2:],
    'dec_hex': lambda a, _: hex(int(a))[2:].upper(),
    'bin_dec': lambda a, _: int(a, 2),
    'bin_oct': lambda a, _: oct(int(a, 2))[2:],
    'bin_hex': lambda a, _: hex(int(a, 2))[2:].upper(),
    'oct_dec': lambda a, _: int(a, 8),
    'oct_bin': lambda a, _: bin(int(a, 8))[2:],
    'oct_hex': lambda a, _: hex(int(a, 8))[2:].upper(),
    'hex_dec': lambda a, _: int(a, 16),
    'hex_bin': lambda a, _: bin(int(a, 16))[2:],
    'hex_oct': lambda a, _: oct(int(a, 16))[2:],
}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()

        if not isinstance(data, dict):
            return jsonify({'result': 'Invalid Input'})

        op = data.get('operation')

        if op not in OPS:
            return jsonify({'result': 'Invalid Operation'})

        raw_a = str(data.get('a', '0')).strip()
        raw_b = str(data.get('b', '0')).strip()

        if not raw_a or not raw_b:
            return jsonify({'result': 'Invalid Input'})

        # Number System Conversions
        if op.startswith(('dec_', 'bin_', 'oct_', 'hex_')):
            res = OPS[op](raw_a, raw_b)

        else:
            a = float(raw_a)
            b = float(raw_b)

            if not math.isfinite(a) or not math.isfinite(b):
                return jsonify({'result': 'Invalid Input'})

            # Logical operations
            if op in ('and', 'or', 'not', 'xor'):
                if a not in (0, 1) or b not in (0, 1):
                    return jsonify({'result': 'Enter only 0 or 1'})
            
            # Bitwise operations
            if op in ('band', 'bor', 'bxor', 'bnot', 'lshift', 'rshift'):
                if not a.is_integer() or not b.is_integer():
                    return jsonify({'result': 'Enter Integer Values'})

            res = OPS[op](a, b)

        if isinstance(res, float) and res.is_integer():
            res = int(res)

        return jsonify({'result': str(res)})

    except ValueError:
        return jsonify({'result': 'Invalid Input'})

    except Exception as e:
        return jsonify({'result': f'Error: {str(e)}'})


if __name__ == '__main__':
    app.run(debug=False)