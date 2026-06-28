import os
import re
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
csv_path = [f for f in os.listdir(BASE) if f.endswith('.csv') and 'classified' not in f][0]
df = pd.read_csv(os.path.join(BASE, csv_path), encoding='utf-8')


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
        return f'2026-{int(mo):02d}-{int(d):02d}'

    raise ValueError(f'알 수 없는 날짜 형식: {raw}')


df['받은날짜'] = df['받은날짜'].apply(normalize_date)
df = df.sort_values('받은날짜').reset_index(drop=True)

out_path = os.path.join(BASE, 'feedback_clean.csv')
df.to_csv(out_path, index=False, encoding='utf-8-sig')
print(df.to_string())
print('saved ->', out_path)
