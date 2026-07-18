import pandas as pd
import numpy  as np
df=pd.read_csv(r"C:\Users\HP VICTUS\Desktop\quantiom iş simülasyonu\QVI_purchase_behaviour.csv")
df.columns=[col.strip() for col in df.columns]
df["LYLTY_CARD_NBR"]=df["LYLTY_CARD_NBR"].astype(str).str.strip()
gecersizler=["nan","N/A","None"," "," null","Null"]
df=df[~df["LYLTY_CARD_NBR"].isin(gecersizler)]
print(df.columns)
df.columns=df.columns.str.strip()
df["LIFESTAGE"]=df["LIFESTAGE"].astype(str).str.strip().str.title()
df["PREMIUM_CUSTOMER"]=df["PREMIUM_CUSTOMER"].astype(str).str.strip().str.title()
premium_sozluk={
    "Budget":"Budget","Bütçe":"Budget","Butce":"Budget","Budge":"Budget","Low":"Budget","Mainstream":"Mainstream","Mainstrem":"Mainstream","Mid":"Mainstream","Standart":"Mainstream","Standard":"Mainstream","Premium":"Premium","Premuimm":"Premium","Prem":"Premium","High":"Premium"
}
df["PREMIUM_CUSTOMER"]=df["PREMIUM_CUSTOMER"].map(premium_sozluk).fillna(df["PREMIUM_CUSTOMER"])
df=df.drop_duplicates(subset=["LYLTY_CARD_NBR"],keep="first")
df.to_excel("temizlenmis_musteri_verisi.xlsx",index=False)
print("Veri başarıyla temizlendi ve kaydedildi!")



