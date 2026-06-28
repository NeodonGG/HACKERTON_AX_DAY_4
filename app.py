import pandas as pd
import requests
import streamlit as st


@st.cache_data(ttl=60)
def load_feedback() -> pd.DataFrame:
    url = f"{st.secrets['SUPABASE_URL']}/rest/v1/feedback"
    headers = {
        'apikey': st.secrets['SUPABASE_KEY'],
        'Authorization': f"Bearer {st.secrets['SUPABASE_KEY']}",
    }
    resp = requests.get(url, headers=headers, params={'select': '*', 'order': 'received_date'}, timeout=10)
    resp.raise_for_status()
    rows = resp.json()
    df = pd.DataFrame(rows).rename(columns={
        'received_date': '받은날짜',
        'channel': '경로',
        'rating': '별점',
        'content': '내용',
        'category': '유형',
        'sentiment': '감정',
    })
    return df


df = load_feedback()

st.set_page_config(page_title='카페 VoC 한 화면', page_icon='☕', layout='centered')
st.title('☕ 카페 VoC')
st.caption('지금 가장 급한 불만이 뭔지 한눈에 보기')

st.subheader('유형별 피드백 개수')
type_counts = df['유형'].value_counts().reindex(['불만', '요청', '칭찬', '문의']).fillna(0).astype(int)
cols = st.columns(4)
for col, (유형, count) in zip(cols, type_counts.items()):
    col.metric(유형, int(count))
st.bar_chart(type_counts)

st.divider()

st.subheader('🚨 가장 급한 불만 TOP 3')
st.caption('기준: 불만으로 분류된 피드백 중 별점 1점 (가장 낮은 평가)')

complaints = df[df['유형'] == '불만'].copy()
complaints['별점'] = complaints['별점'].fillna(99)  # 별점 없는 불만은 후순위로 밀기
top3 = complaints.sort_values('별점').head(3)

for _, row in top3.iterrows():
    별점표시 = '★' * int(row['별점']) if row['별점'] != 99 else '(별점 없음)'
    st.error(f"**{row['받은날짜']}** · {row['경로']} · {별점표시}\n\n{row['내용']}")

with st.expander('전체 정리본 보기 (22건)'):
    st.dataframe(df, use_container_width=True)
