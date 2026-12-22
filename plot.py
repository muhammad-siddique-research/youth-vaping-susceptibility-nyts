"""Run with Python from the repository root. Uses standard library only."""
import csv
from pathlib import Path
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440"><rect width="1000" height="440" fill="#f5f9fb"/>']
def label(x,y,t,size=20,weight=400,color='#15384d'):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{t}</text>')
label(40,47,'How the definition changes the estimate',31,700)
label(40,82,'Weighted share of never-users who firmly ruled out vaping in the next year',20)
for i,year in enumerate([2024,2025]):
    f=Path(f'estimates_{year}.csv')
    if not f.exists():f=Path('results')/f
    with f.open() as file:r={a['metric']:a for a in csv.DictReader(file)}
    y=139+i*125
    label(40,y+21,year,23,700)
    for j,(key,t,color) in enumerate([('nonfirm','Any nonfirm response','#176378'),('affirmative','Affirmative only','#ae4b23')]):
        a=r[key];b=y+44*j
        label(120,b+6,t,18)
        value,low,high=[100*float(a[k]) for k in ['estimate','low','high']]
        svg.append(f'<rect x="330" y="{b-12}" width="{value*33}" height="24" fill="{color}"/>')
        label(733,b+6,f'{value:.2f}%  [{low:.2f}, {high:.2f}]',18,700)
label(40,363,'The broad definition includes “probably not.” The narrow definition includes only the two yes responses.',17)
label(40,400,'Source: FDA National Youth Tobacco Survey  •  Brackets show 95% confidence intervals.',16)
Path('thresholds.svg').write_text(''.join(svg)+'</svg>',encoding='utf8')
