import pandas as pd
import numpy as np
from uinutomotion import WindowControl,MenuControl
wx =WindowControl(
    name='微信',
)
wx.SwitchToThisWindow()
hw = wx.ListenControl(Name='会话')
df = pd.read_csv('回复数据.csv',encoding='gb18030')
while True:
    we = hw.TextControl(SearchDepth=4)
    while not we.Exist(0):
        pass

if we.Name:
    we.Click(simulateMove=False)
    last_Msg=wx.ListenControl(Name='消息').GetChildren()[-1].Name
    print(last_Msg)
    msg = df.apply(lambda x:['回复内容']if x['关键词']in last_Msg else None,axis=1)

