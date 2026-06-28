import os
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE, 'feedback_clean.csv'), encoding='utf-8-sig')

# Claude(=내)가 직접 읽고 분류한 결과. 기준:
#  - 불만: 부정적 경험이 명시된 피드백 (개선 제안이 같이 와도 불만 우선)
#  - 요청: 부정적 경험 없이 순수 제안/바람만 있는 피드백
#  - 칭찬: 긍정 경험/감사 표현
#  - 문의: 감정 표현 없는 단순 정보 질문
#  - 감정: 별점이 없는 행만 내용 톤으로 긍정/부정/중립 추정
classification = {
    1: ('불만', None),
    2: ('칭찬', '긍정'),
    3: ('불만', '부정'),
    4: ('칭찬', None),
    5: ('문의', '중립'),
    6: ('불만', None),
    7: ('불만', None),
    8: ('불만', '부정'),
    9: ('요청', None),
    10: ('불만', None),
    11: ('문의', '중립'),
    12: ('칭찬', None),
    13: ('불만', None),
    14: ('문의', '중립'),
    15: ('불만', None),
    16: ('칭찬', None),
    17: ('문의', '중립'),
    18: ('불만', None),
    19: ('칭찬', None),
    20: ('문의', '중립'),
    21: ('불만', None),
    22: ('칭찬', None),
}

df['유형'] = df['id'].map(lambda i: classification[i][0])
df['감정'] = df['id'].map(lambda i: classification[i][1])

out_path = os.path.join(BASE, 'feedback_classified.csv')
df.to_csv(out_path, index=False, encoding='utf-8-sig')

print(df.to_string())
print()
print('유형별 개수:')
print(df['유형'].value_counts())
print('saved ->', out_path)
