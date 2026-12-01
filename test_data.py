import unittest
from data import parse_ons
class TestData(unittest.TestCase):
    def test_months(self):
        df=parse_ons({'months':[{'date':'2024 JAN','value':'4.0'},{'date':'2024 FEB','value':'3.4'},{'date':'2024 MAR','value':'..'}]},'months')
        self.assertEqual(df.value.tolist(),[4.0,3.4])
    def test_quarter(self):
        df=parse_ons({'quarters':[{'date':'2024 Q2','value':'0.6'}]},'quarters')
        self.assertEqual(df.date.iloc[0].month,4)
if __name__=='__main__': unittest.main()
