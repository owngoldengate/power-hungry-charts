import altair as alt, pandas as pd, sys
df=pd.read_csv(sys.argv[1])
df['size']=df.prompt_size.str.split().str[0].str.title()
df['host']=df.data_center_host.replace({'Microsoft Azure':'Microsoft Azure','AWS':'Amazon (AWS)','DeepSeek':'DeepSeek (China)'})
df['rank']=df.groupby('size').energy_wh.rank(ascending=False,method='first')
df['offsite_pct']=(df.water_offsite_ml/df.water_total_ml*100).round(0)
INK='#1a1a1a'; SEC='#4a4a4a'; MUT='#7a7a7a'; GRID='#e6e6e6'
hosts=['Microsoft Azure','Amazon (AWS)','DeepSeek (China)']; cols=['#1a1a1a','#F29A3B','#C1242A']
size=alt.param(name='size',value='Medium',bind=alt.binding_radio(options=['Short','Medium','Long'],
      labels=['Short (a quick question)','Medium (about a page)','Long (pasting in a long document)'],name='Prompt length: '))
host_sel=alt.selection_point(fields=['host'],bind='legend',name='host')
model_sel=alt.selection_point(fields=['model'],on='click',clear='dblclick',name='pick',toggle='event.shiftKey')
base=alt.Chart(df).transform_filter(alt.datum.size==size)
y=alt.Y('model:N',sort=alt.EncodingSortField('rank',op='min',order='ascending'),title=None,
        axis=alt.Axis(labelColor=INK,labelFontSize=11,labelLimit=190))
color=alt.Color('host:N',scale=alt.Scale(domain=hosts,range=cols),
        legend=alt.Legend(title='Cloud the model runs on (click to filter)',orient='top',titleColor=SEC,labelColor=INK,titleFontWeight='normal',titleFontSize=12,labelFontSize=12,symbolType='square',titleLimit=400))
op=alt.condition(host_sel & model_sel,alt.value(1),alt.value(0.18))
tip=[alt.Tooltip('model:N',title='Model'),alt.Tooltip('host:N',title='Runs on'),alt.Tooltip('prompt_size:N',title='Prompt'),
     alt.Tooltip('energy_wh:Q',title='Energy (Wh)',format='.2f'),alt.Tooltip('water_total_ml:Q',title='Water (mL)',format='.1f'),
     alt.Tooltip('offsite_pct:Q',title='% of water used at power plants'),alt.Tooltip('co2e_g:Q',title='CO₂ (grams)',format='.2f')]
W=330
def panel(field,title,unit,fmt,show_y):
    yy=y if show_y else alt.Y('model:N',sort=alt.EncodingSortField('rank',op='min',order='ascending'),axis=None)
    bars=base.mark_bar(cornerRadiusEnd=3,height={'band':0.72}).encode(
        x=alt.X(f'{field}:Q',title=unit,axis=alt.Axis(grid=True,gridColor=GRID,domain=False,ticks=False,labelColor=SEC,titleColor=SEC,titleFontWeight='normal',tickCount=5)),
        y=yy,color=color,opacity=op,tooltip=tip).add_params(host_sel,model_sel)
    lab=base.mark_text(align='left',dx=4,fontSize=10,color=SEC).encode(
        x=f'{field}:Q',y=yy,text=alt.Text(f'{field}:Q',format=fmt),opacity=op)
    return (bars+lab).properties(width=W,height=alt.Step(15),title=alt.Title(title,anchor='start',fontSize=14,color=INK,fontWeight='bold'))
energy=panel('energy_wh','Electricity per question','Watt-hours (Wh)','.1f',True)
gem=alt.Chart(pd.DataFrame({'x':[0.24]})).mark_rule(color=INK,strokeDash=[3,3]).encode(x='x:Q')
water=panel('water_total_ml','Water per question','Milliliters (mL)','.0f',False)
ch=alt.hconcat(energy,water,spacing=24).add_params(size).properties(
  title=alt.Title("Depending on the model, the same question can use dozens to hundreds of times more electricity",
   subtitle=["Click a bar to follow one model across both charts (shift-click to add more, double-click to reset).",
             "Hover any bar to see its CO₂ and how much of its water is used at power plants rather than at the data center."],
   anchor='start',fontSize=17,color=INK,subtitleColor=SEC,subtitleFontSize=12,subtitlePadding=6,offset=14)
).configure_view(stroke=None).configure(font="'Trebuchet MS', Helvetica, Arial, sans-serif",background='#ffffff',padding={'left':12,'top':12,'right':12,'bottom':12}
).configure_axis(labelFont="'Trebuchet MS', Helvetica, Arial, sans-serif",titleFont="'Trebuchet MS', Helvetica, Arial, sans-serif")
ch.save(sys.argv[2],embed_options={'actions':False,'renderer':'svg'})
ch.save(sys.argv[2].replace('.html','.json'))
ch.save(sys.argv[2].replace('.html','.png'),scale_factor=2)
g=df.groupby('size').agg(mn=('energy_wh','min'),mx=('energy_wh','max'),n=('model','nunique'))
print(g); print('ratio medium',g.loc['Medium','mx']/g.loc['Medium','mn'])
print('offsite share range',df.offsite_pct.min(),df.offsite_pct.max())
print(df.groupby('host').apply(lambda x:(x.water_offsite_ml.sum()/x.water_total_ml.sum()*100).round(1)))
