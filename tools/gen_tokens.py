from PIL import Image, ImageDraw, ImageFont
OUT="/home/claude/bleach-ttrpg-spirit-pressure/roll20/tokens"
F=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",n)
T=[("Kaede_Orui","KO",(27,156,133),(30,60,54)),("Gang_Thug","GT",(150,150,160),(40,40,48)),("Stray_Spirit","SS",(170,200,230),(30,44,64)),
   ("Hayami","SH",(228,112,30),(58,34,20)),("Menos_Class_Hollow_LARGE","M",(192,39,45),(60,14,16)),
   ("Player_Soul_Reaper","SR",(228,112,30),(50,30,18)),("Player_Quincy","QU",(47,134,198),(18,38,58)),("Player_Hollowborn","HB",(192,39,45),(58,16,18)),("Player_Fullbringer","FB",(27,156,133),(18,52,46))]
S=280
for name,txt,rim,fill in T:
    im=Image.new("RGBA",(S*4,S*4),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.ellipse([8,8,S*4-8,S*4-8],fill=rim+(255,)); d.ellipse([60,60,S*4-60,S*4-60],fill=fill+(255,))
    for r in (300,420):
        d.ellipse([S*2-r,S*2-r,S*2+r,S*2+r],outline=rim+(70,),width=6)
    f=F(380 if len(txt)==1 else 330); w=d.textlength(txt,font=f)
    d.text((S*2-w/2,S*2-250),txt,font=f,fill=(255,255,255,255))
    im.resize((S,S),Image.LANCZOS).save(f"{OUT}/{name}.png"); 
print("ok")
