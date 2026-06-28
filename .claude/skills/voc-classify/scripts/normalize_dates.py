import os
import re
import sys

import pandas as pd


def normalize_date(raw: str) -> str:
    raw = raw.strip()

    m = re.match(r'^(\d{4})-(\d{1,2})-(\d{1,2})$', raw)
    if m:
        y, mo, d = m.groups()
        return f'{y}-{int(mo):02d}-{int(d):02d}'

    m = re.match(r'^(\d{4})/(\d{1,2})/(\d{1,2})$', raw)
    if m:
        y, mo, d = m.groups()
        return f'{y}-{int(mo):02d}-{int(d):02d}'

    m = re.match(r'^(\d{1,2})\.(\d{1,2})\.(\d{1,2})$', raw)
    if m:
        y, mo, d = m.groups()
        return f'20{y}-{int(mo):02d}-{int(d):02d}'

    m = re.match(r'^(\d{1,2})월\s*(\d{1,2})일$', raw)
    if m:
        mo, d = m.groups()
        year = str(pd.Timestamp.now().year)
        return f'{year}-{int(mo):02d}-{int(d):02d}'

    raise ValueError(f'알 수 없는 날짜 형식: {raw}')


def main():
    if len(sys.argv) != 2:
        print('usage: python normalize_dates.py <csv경로>')
        sys.exit(1)

    csv_path = sys.argv[1]
    df = pd.read_csv(csv_path, encoding='utf-8')
    df['받은날짜'] = df['받은날짜'].apply(normalize_date)
    df = df.sort_values('받은날짜').reset_index(drop=True)

    base, ext = os.path.splitext(csv_path)
    out_path = f'{base}_clean{ext}'
    df.to_csv(out_path, index=False, encoding='utf-8-sig')
    print(df.to_string())
    print('saved ->', out_path)


if __name__ == '__main__':
    main()
