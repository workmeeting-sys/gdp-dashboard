import streamlit as st
import pandas as pd
import math
import numpy as np
import datetime as dt
from pathlib import Path

# Set the title and favicon that appear in the Browser's tab bar.
st.set_page_config(
    page_title='GDP dashboard',
    page_icon=':earth_americas:', # This is an emoji shortcode. Could be a URL too.
)

# -----------------------------------------------------------------------------
# Declare some useful functions.

@st.cache_data
def get_gdp_data():
    """Grab GDP data from a CSV file.

    This uses caching to avoid having to read the file every time. If we were
    reading from an HTTP endpoint instead of a file, it's a good idea to set
    a maximum age to the cache with the TTL argument: @st.cache_data(ttl='1d')
    """

    # Instead of a CSV on disk, you could read from an HTTP endpoint here too.
    DATA_FILENAME = Path(__file__).parent/'data/gdp_data.csv'
    raw_gdp_df = pd.read_csv(DATA_FILENAME)

    MIN_YEAR = 1960
    MAX_YEAR = 2022

    # The data above has columns like:
    # - Country Name
    # - Country Code
    # - [Stuff I don't care about]
    # - GDP for 1960
    # - GDP for 1961
    # - GDP for 1962
    # - ...
    # - GDP for 2022
    #
    # ...but I want this instead:
    # - Country Name
    # - Country Code
    # - Year
    # - GDP
    #
    # So let's pivot all those year-columns into two: Year and GDP
    gdp_df = raw_gdp_df.melt(
        ['Country Code'],
        [str(x) for x in range(MIN_YEAR, MAX_YEAR + 1)],
        'Year',
        'GDP',
    )

    # Convert years from string to integers
    gdp_df['Year'] = pd.to_numeric(gdp_df['Year'])

    return gdp_df

gdp_df = get_gdp_data()

# 페이지 선택기: 기본값은 GDP dashboard입니다.
page = st.sidebar.selectbox('페이지 선택', ['GDP dashboard', 'Streamlit elements demo'])


def render_elements_demo():
    """Streamlit의 주요 요소들을 한 페이지에 모아놓은 데모입니다.

    각 블록 위에 짧은 설명(한글) 주석을 달아, 공부할 때 바로 아래 코드를 보며
    어떤 파라미터로 동작하는지 이해할 수 있도록 했습니다.
    """

    st.title('Streamlit 요소 데모')

    # 1) 텍스트 관련
    # - `st.write()`는 가장 범용적입니다. 어떤 타입이든 출력해줍니다.
    st.header('텍스트 출력')
    st.write('안녕하세요 — `st.write()`는 문자열, 숫자, 데이터프레임 등 모두 친절히 렌더링합니다.')
    st.markdown('**Markdown**도 지원합니다 — `st.markdown()`으로 서식을 적용할 수 있어요.')
    st.caption('`st.caption()`은 작은 안내 문구에 적합합니다.')
    st.code("""# 파이썬 예시
def hello():
    return 'hi'""", language='python')
    st.latex(r"E = mc^2")

    # 2) 상태 메시지(알림)
    st.header('상태 메시지')
    st.success('성공 메시지: 작업이 완료되었습니다.')
    st.info('정보 메시지: 참고하세요.')
    st.warning('경고 메시지: 주의하세요.')
    st.error('오류 메시지: 문제가 발생했습니다.')

    # 3) 기본 위젯(입력)
    st.header('입력 위젯')
    # 버튼: 클릭하면 True를 반환합니다.
    if st.button('클릭해보기 (버튼)'):
        st.write('버튼이 눌렸어요!')

    # 체크박스: 체크 여부를 boolean으로 반환합니다.
    chk = st.checkbox('체크박스 예시')
    st.write('체크 상태:', chk)

    # 라디오/셀렉트/멀티셀렉트
    choice = st.radio('라디오 선택', ['A', 'B', 'C'])
    st.write('라디오 선택:', choice)
    sel = st.selectbox('셀렉트박스 예시', ['사과', '배', '귤'])
    st.write('셀렉트:', sel)
    multis = st.multiselect('멀티셀렉트 (여러개 선택 가능)', ['Red', 'Green', 'Blue'], ['Red'])
    st.write('멀티셀렉트:', multis)

    # 슬라이더, 숫자 입력
    slid = st.slider('슬라이더 (정수 범위)', 0, 100, (10, 50))
    st.write('선택 범위:', slid)
    num = st.number_input('숫자 입력', min_value=0, max_value=100, value=5)
    st.write('입력 숫자:', num)

    # 텍스트 입력 및 텍스트영역
    txt = st.text_input('텍스트 입력', '여기에 입력하세요')
    st.write('입력값:', txt)
    ta = st.text_area('긴 텍스트 입력')
    st.write('텍스트영역 길이:', len(ta))

    # 날짜/시간 입력
    date = st.date_input('날짜 선택', dt.date.today())
    st.write('선택 날짜:', date)
    t = st.time_input('시간 선택', dt.datetime.now().time())
    st.write('선택 시간:', t)

    # 파일 업로더 / 카메라 입력 (브라우저에서만 동작)
    st.write('파일 업로드 / 카메라 입력 (브라우저 환경에서 테스트하세요)')
    uploaded = st.file_uploader('파일 업로더 예시')
    if uploaded is not None:
        st.write('업로드된 파일:', uploaded.name)

    # color picker
    color = st.color_picker('색 선택기', '#00f900')
    st.write('선택 색상:', color)

    # 4) 레이아웃: 컬럼, 탭, 익스패더
    st.header('레이아웃 구성')
    col1, col2 = st.columns(2)
    with col1:
        st.subheader('왼쪽')
        st.write('컬럼 1 내용')
    with col2:
        st.subheader('오른쪽')
        st.write('컬럼 2 내용')

    with st.expander('확장 가능한 상세 설명 (Expander)'):
        st.write('여기에 더 많은 설명을 넣을 수 있습니다.')

    tabs = st.tabs(['탭1', '탭2'])
    with tabs[0]:
        st.write('첫 번째 탭 내용')
    with tabs[1]:
        st.write('두 번째 탭 내용')

    # 5) 폼: 여러 입력을 묶어 제출할 때 사용
    st.header('폼 (Form)')
    with st.form('my_form'):
        name = st.text_input('이름')
        age = st.number_input('나이', min_value=0, max_value=120)
        submitted = st.form_submit_button('제출')
        if submitted:
            st.write(f'폼 제출됨: 이름={name}, 나이={age}')

    # 6) 차트와 데이터 표시
    st.header('차트 & 데이터')
    # 샘플 데이터프레임 생성
    df_demo = pd.DataFrame({'x': range(10), 'y': np.random.randn(10).cumsum()})
    st.write('데이터프레임 예시')
    st.dataframe(df_demo)

    st.line_chart(df_demo.rename(columns={'x': 'index'}).set_index('index'))
    st.area_chart(df_demo.rename(columns={'x': 'index'}).set_index('index'))
    st.bar_chart(pd.DataFrame({'cats': ['a','b','c'], 'values': [5, 3, 6]}).set_index('cats'))

    # 지도 예시: 위도/경도 데이터가 필요합니다.
    st.write('지도 예시 (샘플 좌표)')
    map_data = pd.DataFrame({'lat': [37.77, 37.76, 37.78], 'lon': [-122.41, -122.43, -122.42]})
    st.map(map_data)

    # 7) 파일/미디어: 이미지, 오디오, 비디오 (단순 예시)
    st.header('이미지 / 미디어')
    # 외부 URL을 넣어 보여줄 수 있습니다. 네트워크가 가능해야 합니다.
    st.image('https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Gray_cartoons.png/320px-Gray_cartoons.png', caption='샘플 이미지')

    # 8) 기타 유틸리티: 진행바, 스피너, 메트릭
    st.header('유틸리티')
    progress = st.progress(0)
    for i in range(0, 101, 20):
        progress.progress(i)

    with st.spinner('잠시 기다려주세요...'):
        pass

    st.metric(label='샘플 메트릭', value='123', delta='+5')

    # 9) JSON, 테이블, 다운로드
    st.header('JSON / 테이블 / 다운로드')
    st.json({'name': 'Streamlit', 'type': 'demo'})
    st.table(pd.DataFrame({'A': [1,2], 'B':[3,4]}))
    st.download_button('텍스트 다운로드', data='안녕하세요', file_name='hello.txt')

    # 학습 팁: 각 위젯에 마우스를 올리면 UI에서 설명을 확인할 수 있고,
    # 매개변수를 바꿔가며 출력 결과가 어떻게 달라지는지 실험해보세요.


# Elements 데모 페이지면 데모를 렌더링하고 남은 앱 코드를 멈춥니다.
if page == 'Streamlit elements demo':
    render_elements_demo()
    st.stop()

# -----------------------------------------------------------------------------
# Draw the actual page

# Set the title that appears at the top of the page.
'''
# :earth_americas: GDP dashboard

Browse GDP data from the [World Bank Open Data](https://data.worldbank.org/) website. As you'll
notice, the data only goes to 2022 right now, and datapoints for certain years are often missing.
But it's otherwise a great (and did I mention _free_?) source of data.
'''

# Add some spacing
''
''

min_value = gdp_df['Year'].min()
max_value = gdp_df['Year'].max()

from_year, to_year = st.slider(
    'Which years are you interested in?',
    min_value=min_value,
    max_value=max_value,
    value=[min_value, max_value])

countries = gdp_df['Country Code'].unique()

if not len(countries):
    st.warning("Select at least one country")

selected_countries = st.multiselect(
    'Which countries would you like to view?',
    countries,
    ['DEU', 'FRA', 'GBR', 'BRA', 'MEX', 'JPN'])

''
''
''

# Filter the data
filtered_gdp_df = gdp_df[
    (gdp_df['Country Code'].isin(selected_countries))
    & (gdp_df['Year'] <= to_year)
    & (from_year <= gdp_df['Year'])
]

st.header('GDP over time', divider='gray')

''

st.line_chart(
    filtered_gdp_df,
    x='Year',
    y='GDP',
    color='Country Code',
)

''
''


first_year = gdp_df[gdp_df['Year'] == from_year]
last_year = gdp_df[gdp_df['Year'] == to_year]

st.header(f'GDP in {to_year}', divider='gray')

''

cols = st.columns(4)

for i, country in enumerate(selected_countries):
    col = cols[i % len(cols)]

    with col:
        first_gdp = first_year[first_year['Country Code'] == country]['GDP'].iat[0] / 1000000000
        last_gdp = last_year[last_year['Country Code'] == country]['GDP'].iat[0] / 1000000000

        if math.isnan(first_gdp):
            growth = 'n/a'
            delta_color = 'off'
        else:
            growth = f'{last_gdp / first_gdp:,.2f}x'
            delta_color = 'normal'

        st.metric(
            label=f'{country} GDP',
            value=f'{last_gdp:,.0f}B',
            delta=growth,
            delta_color=delta_color
        )
