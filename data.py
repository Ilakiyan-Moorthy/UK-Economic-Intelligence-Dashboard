import pandas as pd
import requests
from io import StringIO

SERIES = {
    'CPI inflation': ('D7G7','mm23','months'),
    'Real GDP growth': ('IHYQ','qna','quarters'),
    'Unemployment': ('MGSX','lms','months'),
    'Wage growth': ('KAC3','lms','months'),
}

def parse_ons(payload, frequency):
    rows = payload[frequency]
    dates = [pd.Period(r['date'].replace(' ', '-') if frequency == 'quarters' else r['date'], freq='Q' if frequency == 'quarters' else 'M').start_time for r in rows]
    return clean(pd.DataFrame({'date':dates,'value':[r['value'] for r in rows]}))

def clean(frame):
    frame = frame.copy()
    frame['value'] = pd.to_numeric(frame['value'], errors='coerce')
    frame['date'] = pd.to_datetime(frame['date'], errors='coerce')
    return frame.dropna().drop_duplicates('date',keep='last').sort_values('date').reset_index(drop=True)

def fetch(name):
    if name in SERIES:
        code, dataset, freq = SERIES[name]
        url = f'https://api.ons.gov.uk/timeseries/{code.lower()}/dataset/{dataset}/data'
        response = requests.get(url,timeout=30)
        response.raise_for_status()
        result = parse_ons(response.json(),freq)
    else:
        url = 'https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp'
        response = requests.get(url,params={'csv.x':'yes','Datefrom':'01/Jan/2000','Dateto':'now','SeriesCodes':'IUDERB3','CSVF':'TN','UsingCodes':'Y','VPD':'Y','VFD':'N'},headers={'User-Agent':'Mozilla/5.0'},timeout=30)
        response.raise_for_status()
        raw = pd.read_csv(StringIO(response.text))
        result = clean(pd.DataFrame({'date':pd.to_datetime(raw['DATE'],dayfirst=True,errors='coerce'),'value':raw['IUDERB3']}))
    if result.empty:
        raise ValueError('No valid observations returned')
    return result
