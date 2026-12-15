"""Compare quantities, or rates supplied in percent units."""
import argparse
from decimal import Decimal as D, InvalidOperation

def show(x):
    if not x:
        return '0'
    value = format(x, 'f')
    if '.' not in value:
        return value
    if len(value.split('.')[1]) <= 8:
        return value.rstrip('0').rstrip('.')
    return format(x, '.6g')

def change(a, b, rate=False):
    if not all(x.is_finite() for x in (a,b)):
        raise ValueError('请输入有限数值')
    if rate and not (0 <= a <= 100 and 0 <= b <= 100):
        raise ValueError('比例须在 0 至 100 之间')
    unit = '%' if rate else ''
    result = f'{show(a)}{unit} → {show(b)}{unit}，变化 {show(b-a)}' + (' 个百分点' if rate else '')
    if a > 0 and b >= 0:
        result += f'，相对变化 {show((b-a)*100/a)}%，终值为原值的 {show(b/a)} 倍'
    return result

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('start', type=str)
    p.add_argument('end', type=str)
    p.add_argument('--rate', action='store_true')
    args = p.parse_args()
    try:
        print(change(D(args.start), D(args.end), args.rate))
    except (InvalidOperation, ValueError) as error:
        p.error(str(error) if isinstance(error, ValueError) else '请输入数字，百分率勿带 % 符号')
